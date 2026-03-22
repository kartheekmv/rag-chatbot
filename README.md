# 🧠 RAG Interview Chatbot

## 🚀 Overview

A production-ready Retrieval-Augmented Generation (RAG) chatbot that answers questions using your own documents with source attribution.

## ✨ Features

* Local LLM via Ollama (no API cost)
* Semantic search with FAISS
* PDF + Markdown ingestion
* Chat UI (Streamlit)
* Source citations in responses
* FastAPI backend
* Modular architecture

---

## 🏗️ Architecture

Docs → Chunk → Embeddings → FAISS → Retrieve → LLM → Answer

---

## ⚙️ Setup

### 1. Clone repo

```bash
git clone <your-repo>
cd rag-chatbot
```

### 2. Create environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
pip install streamlit
```

### 4. Start Ollama

```bash
ollama run llama3
```

(Exit after it loads)

---

## 📥 Ingest Documents

Add files to:

```
data/docs/
```

Run:

```bash
python3 scripts/ingest.py
```

---

## 🌐 Run Backend

```bash
uvicorn app.main:app --reload
```

---

## 💬 Run Chat UI

```bash
streamlit run ui.py
```

Open:

```
http://localhost:8501
```

---

## 🧪 CLI Chat (optional)

```bash
python3 scripts/chat.py
```

---

## 📌 Example Use Cases

* Interview preparation
* Personal knowledge base
* Document Q&A system

---

## 🧠 Future Improvements

* Reranking for better retrieval
* Streaming responses
* Chat memory
* Hybrid search (BM25 + vector)
* Deployment (Docker + cloud)

---

### System Notes
- Vector DB: FAISS for fast semantic search (can swap with Pinecone/Weaviate for enterprise)
- LLM: Local Ollama by default; can use cloud-hosted Hugging Face models
- Designed modularly for scalable, production-ready RAG pipelines
- UI: Streamlit chat interface with source previews for transparency

---