# DocuMind AI - Multi-PDF Chat & Knowledge Assistant 🧠📄

Chat with your documents. Upload multiple PDFs or scanned images, ask questions, and get answers directly from your documents - with Mindmap & Flowchart.

## ✨ What It Does

- Upload multiple PDFs and scanned images at once
- Ask questions and get context-aware answers from your documents
- Auto-generate Mind Map from document content
- Auto-generate Flowchart from document content
- Works with both text PDFs and scanned / image-based PDFs

## 🛠️ Tools & Tech Used

**Language & Backend:**
Python, Flask, REST APIs

**Generative AI & RAG Stack:**
LangChain, RAG (Retrieval-Augmented Generation), Prompt Engineering, Ollama (Local LLM)

**Embeddings & Vector DB:**
Sentence Transformers (all-MiniLM-L6-v2), FAISS, ChromaDB, Semantic Search

**Document AI & Visualization:**
PyMuPDF, Tesseract OCR, Graphviz

**Tools:**
Git, GitHub, VS Code

## ⚙️ How It Works

1. **Ingestion:** PyMuPDF reads text PDFs, Tesseract OCR reads scanned images
2. **Chunking & Embedding:** Document split into chunks, converted to embeddings using all-MiniLM-L6-v2
3. **Vector Search:** Chunks stored in FAISS / ChromaDB, top relevant chunks retrieved
4. **Answer Generation:** Ollama LLM generates answer strictly from retrieved context
5. **Visualization:** Graphviz creates Mindmap & Flowchart from document insights

## 📁 Project Structure

```text
Project/DocuMind-AI/
├── app.py
├── utils/
│   ├── pdf_reader.py
│   ├── vector_store.py
│   ├── chatbot.py
│   ├── mindmap.py
│   └── flowchart.py
├── templates/
├── static/
└── requirements.txt
```

## 🚀 How to Run

```bash
pip install -r requirements.txt
python app.py
```

Open in browser: http://127.0.0.1:5000
**Note: Ollama must be installed and running locally for chat to work.**

## 🎯 What I Learned
- Building end-to-end RAG pipeline from scratch
- Hybrid ingestion for text + scanned documents
- Vector search with FAISS & ChromaDB
- Local LLM orchestration with Ollama
- Clean modular backend architecture with Flask

Built by Bettam Anand | B.Tech CSE (Data Science)
