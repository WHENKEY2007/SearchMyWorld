<div align="center">

# 🌐 SearchMyWorld

### **iQOO Builders Cup – India Edition | Track: Productivity**

**"You don't need to remember where you saved it. Your AI remembers."**

*An AI-Native, 100% Offline Personal Digital Memory & Hybrid Information Retrieval Engine — Working Local Core with Mobile-First & iQOO 16 Round 2 Roadmap.*

[![Hackathon](https://img.shields.io/badge/iQOO_Builders_Cup-India_Edition-FF6A00?style=for-the-badge)](https://iqoobuilderscup.reskilll.com/)
[![Track](https://img.shields.io/badge/Track-Productivity-0F766E?style=for-the-badge)](https://iqoobuilderscup.reskilll.com/)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev)
[![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![SQLite](https://img.shields.io/badge/SQLite-FTS5_BM25-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![Local-First](https://img.shields.io/badge/Privacy-100%25_Offline-success?style=for-the-badge)](https://github.com/WHENKEY2007/SearchMyWorld)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

</div>

---

## 📖 Table of Contents

- [Hackathon Alignment (iQOO Builders Cup)](#-hackathon-alignment-iqoo-builders-cup)
- [Overview: Problem & Solution](#-overview-problem--solution)
- [Key Features (Implemented Today)](#-key-features-implemented-today)
- [System Architecture](#-system-architecture)
- [Mobile-First & iQOO 16 Roadmap (Round 2 & Finale)](#-mobile-first--iqoo-16-roadmap-round-2--finale)
- [The 9 Dedicated Workspaces](#-the-9-dedicated-workspaces)
- [Technology Stack](#-technology-stack)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [One-Click Launch (Recommended)](#one-click-launch-recommended)
  - [Desktop Shell & Manual Developer Setup](#desktop-shell--manual-developer-setup)
  - [Tests & Reproducible Benchmarks](#tests--reproducible-benchmarks)
- [Repository Structure](#-repository-structure)
- [Engineering Highlights](#-engineering-highlights)
- [Privacy & Security Guarantees](#-privacy--security-guarantees)
- [Demo & Submission Links](#-demo--submission-links)
- [License](#-license)

---

## 🏆 Hackathon Alignment (iQOO Builders Cup)

| Requirement | How SearchMyWorld Addresses It |
| :--- | :--- |
| **Event & Platform** | **iQOO Builders Cup – India Edition** ([Reskilll Portal](https://iqoobuilderscup.reskilll.com/)) |
| **Selected Track** | **Productivity** — Eliminating manual folder hunting, turning opaque screenshots into searchable knowledge, and reconstructing scattered project context in milliseconds. |
| **AI-Native Build Quality** | Not a cloud LLM wrapper. Runs **on-device** dense embeddings (`all-MiniLM-L6-v2`), **RapidOCR (ONNX Runtime)**, **SQLite FTS5 BM25**, **Reciprocal Rank Fusion ($k=60$)**, and optional local **Ollama / llama.cpp** synthesis with deterministic grounded fallback. |
| **Technical Depth** | Decoupled FastAPI + SQLite WAL architecture, binary `float32` vector storage, SHA-256 incremental indexing, 5-tier evidence-backed project reconstruction, and dual-axis temporal parsing. |
| **Mobile-First & iQOO 16 Path** | **Round 1** ships the complete, runnable local-first AI engine and UI. **Round 2 & Grand Finale** port the lightweight ONNX/SQLite pipeline onto Android / **iQOO 16** with NNAPI/NPU acceleration and local Phone ↔ PC memory sync (detailed in [Mobile-First & iQOO 16 Roadmap](#-mobile-first--iqoo-16-roadmap-round-2--finale)). |

---

## 🌟 Overview: Problem & Solution

### The Problem
Students, developers, and professionals generate thousands of unorganized digital artifacts across `Downloads`, `Desktop`, messaging folders, and mobile screenshot galleries—lecture slides (`.pptx`), reports (`.pdf`), specs (`.docx`), notes (`.md`/`.txt`), receipts, and terminal/UI screenshots (`.png`/`.jpg`).

Traditional device search is broken:
- **Filename-bound:** Searching *"database sharding notes"* fails if the file was saved as `sync_v2_final.docx`.
- **Screenshot-blind:** Images and phone screenshots remain unsearchable black boxes unless manually renamed.
- **Privacy vs. Intelligence Dilemma:** Cloud AI assistants demand uploading sensitive personal, academic, or enterprise documents to third-party servers and incur per-token API costs.

### The Solution
**SearchMyWorld** is a **100% offline, privacy-first personal digital memory system**:
1. **Reads Inside Content, Not Just Names:** Streams and chunks text with page/slide provenance from `.pdf`, `.docx`, `.pptx`, `.md`, and `.txt`.
2. **Turns Screenshots into Interactive Visual Memory:** Extracts text and word-level polygon bounding boxes locally via RapidOCR (ONNX Runtime).
3. **Hybrid Retrieval via Reciprocal Rank Fusion ($k=60$):** Fuses exact filename priority, SQLite FTS5 BM25 lexical matching, and 384-dimensional dense semantic similarity.
4. **Reconstructs Project History:** Audits scattered notes into a 5-tier verifiable status breakdown with contradiction detection and grounded citations.
5. **Zero Cloud Egress:** Every index, embedding, OCR pass, and query stays strictly on-device.

---

## ✨ Key Features (Implemented Today)

- **🚀 Hybrid Lexical + Semantic Search (RRF $k=60$):** Finds both exact identifiers (error codes, variable names, filenames) and conceptual queries (*"how does authentication work?"*) with transparent match-reason explanations.
- **🔍 Interactive Visual Memory (Local OCR):** Powered by `rapidocr-onnxruntime`, extracting text and polygon bounding boxes on-device with query-term highlighting, confidence inspection, click-to-copy words, and native clipboard image copy.
- **🧩 Flagship Project Reconstruction Engine:** Assembles distributed project files into original idea extraction, key technical decisions, architectural evolution, conflict detection, and **5-tier feature status classification** (*Verified Implemented*, *In Progress*, *Pending*, *Proposed*, *Unknown*).
- **🤖 Grounded Memory Assistant:** Answers questions across your entire indexed memory or a single focused document, citing source files and page numbers. Connects to local Ollama (`127.0.0.1:11434`) when running, with a deterministic extractive fallback offline so it never hallucinates unindexed facts.
- **⏱️ Dual-Axis Chronological Timeline:** Separates physical filesystem timestamps from dates mentioned inside document text.
- **🗂️ Smart Collections & SHA-256 Deduplication:** Groups indexed files into smart categories and detects duplicate files via cryptographic SHA-256 hashing for safe space reclamation.
- **⚡ Real-Time Background Watcher & Incremental Sync:** Automatically watches configured folders (polling every 15s) and skips unchanged files via SHA-256 content hashes.
- **🎨 Editorial Porcelain UI + Native Desktop Shell:** React 18 + TypeScript SPA with Light/Dark mode (`Instrument Serif`, `Plus Jakarta Sans`, `JetBrains Mono`), runnable in browser, PyWebView native window (`desktop/app.py`), or Tauri v2 wrapper (`desktop/tauri`).

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    Client & Native Shell Layer                          │
│  - React 18 + TypeScript + Tailwind CSS (SPA served by FastAPI or Vite) │
│  - PyWebView Native Shell (desktop/app.py) & Tauri v2 (desktop/tauri)   │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │ REST JSON API (127.0.0.1:8000/api)
┌────────────────────────────────────▼────────────────────────────────────┐
│                  FastAPI Asynchronous Core Engine                       │
│                                                                         │
│  ┌──────────────────────────────┐    ┌───────────────────────────────┐  │
│  │     Document Extractors      │    │     Local AI & Embeddings     │  │
│  │ - PyMuPDF (PDF pages)        │    │ - sentence-transformers       │  │
│  │ - python-docx (Word/tables)  │    │ - all-MiniLM-L6-v2 (384-dim)  │  │
│  │ - python-pptx (Slides)       │    │ - PyTorch (CUDA / CPU)        │  │
│  │ - RapidOCR (Image + boxes)   │    │ - RapidOCR ONNX Runtime       │  │
│  │ - TXT / Markdown Chunker     │    │ - Reciprocal Rank Fusion k=60 │  │
│  └──────────────────────────────┘    └───────────────────────────────┘  │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │      Intelligence, Reconstruction & Grounded Assistant Layer      │  │
│  │ - 5-Tier Verifiable Evidence Classification & Conflict Detection  │  │
│  │ - Document Comparison & Dual-Axis Temporal Timeline               │  │
│  │ - Grounded Chat (Local Ollama / Deterministic Extractive Fallback)│  │
│  └───────────────────────────────────────────────────────────────────┘  │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │ Local Disk I/O (SQLite WAL Mode)
┌────────────────────────────────────▼────────────────────────────────────┐
│                 Local Storage & Hybrid Index Engine                     │
│  - SQLite FTS5 Virtual Table (BM25 + Porter Stemming)                   │
│  - Binary float32 Vector BLOBs (Vectorized NumPy Cosine Similarity)     │
│  - OCR Polygon Bounding Boxes JSON & Image Metadata                     │
│  - SHA-256 File Hashes for Incremental Re-indexing & Deduplication      │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 📱 Mobile-First & iQOO 16 Roadmap (Round 2 & Finale)

> **Transparency Note for Evaluators:** The current repository delivers the **fully functional local-first backend, AI retrieval/OCR pipeline, React UI, and desktop shells** for Round 1 verification. Below is the **Round 2 (Dec 16–20) & Grand Finale (iQOO 16, Dec 26–27)** mobile-first execution roadmap built directly on this lightweight ONNX + SQLite architecture.

### Why SearchMyWorld Belongs on a Smartphone
Most personal information clutter originates on mobile: **screenshots of UPI receipts, lecture boards, error photos, downloaded PDFs, and WhatsApp documents**. Because SearchMyWorld already avoids heavy server-side vector databases and proprietary cloud APIs—relying instead on **SQLite FTS5 + compact ONNX/384-dim embeddings**—its retrieval stack maps naturally to flagship Android silicon like the **iQOO 16**.

### Planned Mobile-First & iQOO 16 Architecture
1. **Android Client & Local-Network Companion (Round 2):**
   - Responsive mobile-first PWA / Android WebView client connecting over secure local LAN to the SearchMyWorld index, plus an Android background share-sheet & `DCIM/Screenshots` + `Download/` sync bridge.
   - **Quick-Capture OCR:** Snap a whiteboard, printed invoice, or handwritten note with the phone camera → immediate on-device OCR indexing and semantic tagging.
2. **On-Device Android AI Execution (Grand Finale on iQOO 16):**
   - Export `all-MiniLM-L6-v2` (INT8/FP16 ONNX) and `RapidOCR` ONNX models to execute natively via **ONNX Runtime Mobile / Android NNAPI / Qualcomm QNN** on the iQOO 16 NPU.
   - Store the identical SQLite WAL + FTS5 schema directly on Android internal storage for **100% airplane-mode mobile search**.
3. **Cross-Device Phone ↔ PC Memory Sync:**
   - Peer-to-peer encrypted Wi-Fi sync of SHA-256 deduplicated chunks and OCR metadata between an iQOO phone and a Windows workstation—delivering unified cross-device personal memory with zero cloud storage.

---

## 🧭 The 9 Dedicated Workspaces

| Workspace | Route | Description |
| :--- | :--- | :--- |
| **Dashboard** | `/` | Control center displaying indexed file counts, chunks, OCR records, folder breakdowns, Smart Collections, bookmarks, and duplicate cleanup. |
| **Smart Search** | `/search` | Hybrid natural-language and keyword search powered by RRF ($k=60$), with extension/type/date/folder/bookmark filters and match explanations. |
| **Visual Memory** | `/visual` | OCR image gallery with interactive word bounding-box overlays, query highlighting, confidence tooltips, word click-to-copy, and image clipboard copy. |
| **My Files** | `/files` | Indexed document explorer with metadata, tags, sorting, and an interactive **Memory Chunks Inspector**. |
| **My Timeline** | `/timeline` | Chronological activity feed separating filesystem modification timestamps from dates extracted inside document text. |
| **Projects** | `/projects` | Dedicated workspaces to group documents, associate project artifacts, and organize notes. |
| **Project Reconstruction** | `/reconstruction` | Audits scattered documents across 5 evidence status tiers (*Verified Implemented*, *In Progress*, *Pending*, *Proposed*, *Unknown*) with citations and conflict alerts. |
| **AI Assistant** | `/assistant` | Persistent conversational assistant grounded strictly in indexed local files (or a single focused document) with clickable source citations. |
| **Settings** | `/settings` | Add/remove monitored directories, trigger incremental or full re-indexing, and manage the local database. |

---

## 🛠️ Technology Stack

### Backend & On-Device AI (`backend/requirements.txt`)
- **Language & API:** Python 3.11+, [FastAPI](https://fastapi.tiangolo.com) (`>=0.110.0`), [Uvicorn](https://www.uvicorn.org) (`>=0.28.0`), Pydantic v2 (`>=2.6.0`)
- **Embeddings:** [`sentence-transformers`](https://www.sbert.net) (`all-MiniLM-L6-v2`, 384-dim dense vectors), `transformers`, `numpy`, PyTorch (CUDA with automatic CPU fallback)
- **Local OCR:** [`rapidocr-onnxruntime`](https://github.com/RapidAI/RapidOCR) (`>=1.3.8`), `Pillow` (`>=10.2.0`)
- **Document Parsers:** `PyMuPDF` (`>=1.23.0`), `python-docx` (`>=1.1.0`), `python-pptx` (`>=0.6.23`)

### Database & Retrieval
- **Storage Engine:** SQLite 3 (WAL mode)
- **Lexical Search:** SQLite FTS5 virtual table with BM25 ranking
- **Vector Search:** Binary `float32` BLOB storage with vectorized NumPy cosine similarity
- **Rank Fusion:** Reciprocal Rank Fusion (`rrf_k=60`) across filename, lexical, and semantic signals
- **Change Detection:** Streaming SHA-256 file hashing

### Frontend & Desktop (`frontend/package.json`, `desktop/`)
- **Web UI:** React 18, TypeScript 5, Vite 5, Tailwind CSS 3, React Router v6, Lucide React
- **Desktop Wrappers:** PyWebView shell (`desktop/app.py`) and Tauri v2 configuration (`desktop/tauri/tauri.conf.json`)

---

## 🚀 Getting Started

### Prerequisites
- **Operating System:** Windows 10 or 11 (64-bit)
- **Python:** Python 3.10+ (3.11+ recommended) added to system `PATH`
- *(Optional)* **Node.js 18+:** Only needed if modifying or rebuilding the frontend (`frontend/dist` is already served by the backend when built)
- *(Optional)* **NVIDIA GPU:** CUDA acceleration is used automatically when available; CPU fallback works out of the box

### One-Click Launch (Recommended)

1. **Clone the repository:**
   ```powershell
   git clone https://github.com/WHENKEY2007/SearchMyWorld.git
   cd SearchMyWorld
   ```

2. **Run the launcher:**
   Double-click `start.bat`, or run in PowerShell:
   ```powershell
   .\start.ps1
   ```

> **First-Run Behavior:** The launcher automatically creates `backend\.venv`, installs Python dependencies from `backend\requirements.txt`, starts the FastAPI backend on `http://127.0.0.1:8000`, and opens SearchMyWorld in your browser.

### Desktop Shell & Manual Developer Setup

- **PyWebView Native Desktop Window:**
  ```powershell
  backend\.venv\Scripts\python.exe desktop\app.py
  ```
- **Manual Backend Server (API + Swagger at `http://127.0.0.1:8000/docs`):**
  ```powershell
  cd backend
  python -m venv .venv
  .\.venv\Scripts\activate
  pip install -r requirements.txt
  python run.py
  ```
- **Frontend Development Server (Vite HMR at `http://localhost:5173`):**
  ```powershell
  cd frontend
  npm install
  npm run dev
  ```

### Tests & Reproducible Benchmarks

- **Run the automated backend test suite (`backend/tests/`):**
  ```powershell
  cd backend
  .\.venv\Scripts\activate
  pytest -v
  ```
- **Run the local reproducible benchmark suite (`backend/benchmark_suite.py`):**
  ```powershell
  cd backend
  .\.venv\Scripts\activate
  python benchmark_suite.py
  ```
  Measures database footprint, SQLite FTS5 BM25 latency, `all-MiniLM-L6-v2` query encoding latency, end-to-end RRF ($k=60$) hybrid search latency, and RapidOCR ONNX inference time on your hardware.

---

## 📂 Repository Structure

```text
SearchMyWorld/
├── backend/
│   ├── app/
│   │   ├── database/         # SQLite WAL connection, schema, FTS5 & vector repository
│   │   ├── extractors/       # PDF (PyMuPDF), DOCX, PPTX, TXT/MD, RapidOCR image extractors
│   │   ├── models/           # Pydantic schemas
│   │   ├── routers/          # FastAPI endpoints (search, files, projects, reconstruction, assistant, stats, timeline, folders, index)
│   │   ├── services/         # Hybrid RRF search, embeddings, chunker, indexer, reconstruction, comparison, assistant, timeline
│   │   ├── config.py         # Runtime & database path settings
│   │   └── main.py           # FastAPI app, background watcher lifespan & SPA fallback
│   ├── tests/                # Pytest test suite (backend, extractors, reconstruction, new features)
│   ├── benchmark_suite.py    # Reproducible local latency & memory benchmark script
│   ├── requirements.txt      # Backend Python dependencies
│   └── run.py                # Uvicorn launcher
├── frontend/
│   ├── src/
│   │   ├── api/              # Typed REST API client
│   │   ├── components/       # TiltCard, FileActionMenu, FileTagList, Sidebar, Header
│   │   ├── context/          # ThemeProvider (Light/Dark Porcelain & Onyx)
│   │   └── pages/            # 9 workspace views
│   └── package.json          # React 18 + Vite 5 + TypeScript dependencies
├── desktop/
│   ├── app.py                # PyWebView native desktop launcher
│   └── tauri/                # Tauri v2 desktop configuration & Rust crate
├── start.bat                 # Windows one-click setup & launch script
├── start.ps1                 # PowerShell one-click setup & launch script
└── README.md                 # Project & hackathon documentation
```

---

## ⚡ Engineering Highlights

### 1. Multi-Signal Reciprocal Rank Fusion ($k=60$)
Instead of fragile linear combinations across incompatible score distributions (unbounded BM25 vs. $[-1, 1]$ cosine similarity), SearchMyWorld fuses three ranked signals in `backend/app/services/search.py`:

$$\text{RRF Score}(d) = \left(\sum_{m \in M} \frac{w_m}{k + r_m(d)}\right) \times \beta(d)$$

Where $k = 60$, $r_m(d)$ is the 1-indexed rank of chunk $d$ in modality $m$, signal weights are $w_{\text{filename}} = 2.5$, $w_{\text{semantic}} = 1.2$, and $w_{\text{lexical}} = 1.0$, and results matched by multiple modalities receive a consensus boost ($\beta = 1.6$).

### 2. Architectural Comparison

| Capability | Standard OS Search | Cloud AI / RAG | **SearchMyWorld** |
| :--- | :---: | :---: | :---: |
| **Retrieval Model** | Filename & substring | Semantic vector (cloud) | **Hybrid RRF ($k=60$): Filename + BM25 + 384-dim Vector** |
| **Data Residency** | Local (no AI) | Cloud upload required | **100% On-Device / Zero Cloud Egress** |
| **Screenshot Search** | None | Cloud Vision API | **Local RapidOCR (ONNX) + Word Bounding Boxes** |
| **Project State Auditing** | None | Generic chat summaries | **5-Tier Evidence Classification + Conflict Detection** |
| **API / Token Cost** | Free | Per-token usage fees | **Free (Zero API / Token Costs)** |

---

## 🛡️ Privacy & Security Guarantees

- **Zero Cloud Telemetry:** No user documents, text chunks, queries, or screenshots are transmitted to external APIs.
- **Read-Only Document Ingestion:** Indexing reads your files without modifying or moving originals (deletion happens only when you explicitly reclaim duplicates).
- **Isolated Local Index:** All SQLite indexes, FTS5 tables, OCR metadata, and vector BLOBs reside locally on your machine.

---

## 🔗 Demo & Submission Links

- **Hackathon Portal:** [iQOO Builders Cup – India Edition (Reskilll)](https://iqoobuilderscup.reskilll.com/)
- **Source Repository:** [github.com/WHENKEY2007/SearchMyWorld](https://github.com/WHENKEY2007/SearchMyWorld)
- **Demo Video / Prototype Build:** *To be linked for Round 2 submission*

---

## 📄 License

This project is open-source under the **MIT License**.
