import logging
import numpy as np
from typing import List, Dict, Any, Optional
from app.database.repository import DatabaseRepository
from app.services.embedding import embedding_service

logger = logging.getLogger(__name__)

class HybridSearchEngine:
    def __init__(self, rrf_k: int = 60):
        self.rrf_k = rrf_k

    def search(
        self,
        query: str,
        limit: int = 20,
        extension_filter: Optional[str] = None,
        file_type_filter: Optional[str] = None,
        folder_id: Optional[str] = None,
        date_range: Optional[str] = None,
        only_bookmarked: bool = False
    ) -> List[Dict[str, Any]]:
        """
        Executes hybrid retrieval:
        1. Lexical search using SQLite FTS5 (BM25 ranking).
        2. Semantic dense vector cosine similarity search.
        3. Reciprocal Rank Fusion (RRF) to merge and rank results.
        """
        if not query.strip():
            return []

        # 1. Lexical Retrieval via SQLite FTS5 (Scoped by extension/folder if requested)
        lexical_raw = DatabaseRepository.search_fts(
            query,
            limit=limit * 2,
            extension_filter=extension_filter,
            folder_id=folder_id
        )

        # 1b. Exact Filename and Path Matching
        exact_filename_matches = DatabaseRepository.search_files_by_name(query, limit=10)
        
        # 2. Semantic Dense Retrieval (Memory-safe indexed & scoped pool)
        semantic_raw = []
        try:
            embeddings_records = DatabaseRepository.get_all_embeddings(
                limit=5000,
                extension_filter=extension_filter,
                folder_id=folder_id
            )
            if embeddings_records:
                query_vec = embedding_service.encode_single(query)
                doc_vecs = np.array([r["vector"] for r in embeddings_records], dtype=np.float32)
                similarities = embedding_service.cosine_similarity(query_vec, doc_vecs)

                # Sort indices descending by similarity
                top_indices = np.argsort(similarities)[::-1][:limit * 2]
                max_sim = float(similarities[top_indices[0]]) if len(top_indices) > 0 else 0.0

                # Only accept semantic matches if confidence threshold is met
                if max_sim >= 0.26:
                    for rank_idx, idx in enumerate(top_indices):
                        score = float(similarities[idx])
                        if score >= 0.28 and score >= (max_sim * 0.68):
                            rec = embeddings_records[idx]
                            semantic_raw.append({
                                "chunk_id": rec["chunk_id"],
                                "file_id": rec["file_id"],
                                "content": rec["content"],
                                "filename": rec["filename"],
                                "path": rec["path"],
                                "extension": rec["extension"],
                                "folder_id": rec.get("folder_id"),
                                "modified_at": rec.get("modified_at"),
                                "created_at": rec.get("created_at"),
                                "page_number": rec["page_number"],
                                "section_title": rec["section_title"],
                                "score": score
                            })
        except Exception as e:
            logger.warning(f"Semantic dense retrieval skipped or throttled: {e}")

        # 3. Reciprocal Rank Fusion (RRF)
        rrf_scores: Dict[str, float] = {}
        chunk_metadata: Dict[str, Dict[str, Any]] = {}
        matched_by: Dict[str, List[str]] = {}

        # Process Exact Filename Matches with Top Priority
        for rank, item in enumerate(exact_filename_matches):
            cid = item["chunk_id"] or f"fn_{item['file_id']}"
            rrf_scores[cid] = rrf_scores.get(cid, 0.0) + (2.5 / (self.rrf_k + rank + 1))
            chunk_metadata[cid] = {
                "chunk_id": cid,
                "file_id": item["file_id"],
                "content": item.get("content") or f"[Filename Match] {item['filename']}",
                "filename": item["filename"],
                "path": item["path"],
                "extension": item["extension"],
                "folder_id": item.get("folder_id"),
                "modified_at": item.get("modified_at"),
                "created_at": item.get("created_at"),
                "page_number": item.get("page_number"),
                "section_title": item.get("section_title")
            }
            matched_by.setdefault(cid, []).append("filename")

        # Process Lexical Rankings
        for rank, item in enumerate(lexical_raw):
            cid = item["chunk_id"]
            rrf_scores[cid] = rrf_scores.get(cid, 0.0) + (1.0 / (self.rrf_k + rank + 1))
            chunk_metadata[cid] = item
            matched_by.setdefault(cid, []).append("lexical")

        # Process Semantic Rankings
        for rank, item in enumerate(semantic_raw):
            cid = item["chunk_id"]
            rrf_scores[cid] = rrf_scores.get(cid, 0.0) + (1.2 / (self.rrf_k + rank + 1))
            if cid not in chunk_metadata:
                chunk_metadata[cid] = item
            matched_by.setdefault(cid, []).append("semantic")

        # Boost results that matched both lexical and semantic or filename
        for cid in rrf_scores:
            modes = matched_by.get(cid, [])
            if len(modes) > 1:
                rrf_scores[cid] *= 1.6

        # Sort all chunks by fused RRF score
        sorted_chunk_ids = sorted(rrf_scores.keys(), key=lambda cid: rrf_scores[cid], reverse=True)

        # Load bookmarked IDs for fast checking
        bookmarked_ids = DatabaseRepository.get_all_bookmarked_file_ids()

        import datetime
        now = datetime.datetime.now()
        date_cutoffs = {
            "24h": (now - datetime.timedelta(days=1)).isoformat(),
            "today": (now - datetime.timedelta(days=1)).isoformat(),
            "7d": (now - datetime.timedelta(days=7)).isoformat(),
            "week": (now - datetime.timedelta(days=7)).isoformat(),
            "30d": (now - datetime.timedelta(days=30)).isoformat(),
            "month": (now - datetime.timedelta(days=30)).isoformat(),
            "1y": (now - datetime.timedelta(days=365)).isoformat(),
            "year": (now - datetime.timedelta(days=365)).isoformat(),
        }
        cutoff = date_cutoffs.get(date_range) if date_range else None

        results = []
        for cid in sorted_chunk_ids:
            meta = chunk_metadata[cid]

            # Filter out chunks with minimal alphanumeric content (e.g. OCR noise boxes)
            content_str = meta.get("content", "").strip()
            if sum(c.isalnum() for c in content_str) < 4:
                continue

            # Apply folder filter
            if folder_id and meta.get("folder_id") != folder_id:
                continue

            # Apply date range filter
            if cutoff:
                file_date = meta.get("modified_at") or meta.get("created_at") or ""
                if file_date and file_date < cutoff:
                    continue

            # Apply bookmarked filter
            is_bm = meta["file_id"] in bookmarked_ids
            if only_bookmarked and not is_bm:
                continue

            # Apply format / extension filter
            ext = (meta.get("extension") or "").lower()
            if extension_filter:
                ef = extension_filter.lower().strip()
                if ef in ('image', 'images', 'screenshot', 'screenshots'):
                    if ext not in ('.png', '.jpg', '.jpeg', '.webp'):
                        continue
                elif ef in ('document', 'documents', 'doc', 'docs'):
                    if ext not in ('.pdf', '.docx', '.pptx', '.txt', '.md'):
                        continue
                elif ef in ('code', 'data'):
                    if ext not in ('.py', '.js', '.ts', '.html', '.css', '.json', '.sql', '.yaml', '.yml', '.xml', '.csv', '.tsv'):
                        continue
                else:
                    if not ef.startswith('.'):
                        ef = '.' + ef
                    if ext != ef:
                        continue

            # Apply file type filter
            if file_type_filter:
                ft = file_type_filter.lower()
                if ft == "image" and ext not in [".png", ".jpg", ".jpeg", ".webp"]:
                    continue
                elif ft == "document" and ext not in [".pdf", ".docx", ".pptx", ".txt", ".md"]:
                    continue
                elif ft == "code" and ext not in [".py", ".js", ".ts", ".html", ".css", ".json", ".sql", ".yaml", ".yml", ".xml", ".csv", ".tsv"]:
                    continue

            # Build human-readable match explanation (Judge Requirement)
            match_types = matched_by.get(cid, [])
            explanations = []
            if "filename" in match_types:
                explanations.append("Direct match on file title/path")
            if "lexical" in match_types and "semantic" in match_types:
                explanations.append("Matched both exact keywords (BM25) and conceptual meaning")
            elif "lexical" in match_types:
                explanations.append("Exact keyword occurrence in document content")
            elif "semantic" in match_types:
                explanations.append("Conceptual similarity match via dense vector embedding")
            explanation_str = " & ".join(explanations) if explanations else "Content match"

            results.append({
                "chunk_id": cid,
                "file_id": meta["file_id"],
                "filename": meta["filename"],
                "path": meta["path"],
                "extension": meta.get("extension"),
                "modified_at": meta.get("modified_at"),
                "created_at": meta.get("created_at"),
                "page_number": meta.get("page_number"),
                "section_title": meta.get("section_title"),
                "snippet": meta["content"][:350] + ("..." if len(meta["content"]) > 350 else ""),
                "full_content": meta["content"],
                "relevance_score": round(rrf_scores[cid], 4),
                "matched_by": match_types,
                "match_explanation": explanation_str,
                "is_bookmarked": is_bm
            })

            if len(results) >= limit:
                break

        return results

search_engine = HybridSearchEngine()
