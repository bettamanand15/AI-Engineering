# DocuMind AI - Multi-Document Chat & Knowledge Assistant 🧠📄

Upload multiple PDFs and images together, ask questions about their content, and get answers - with Mindmap & Flowchart.

## ✨ What It Does

- Upload multiple PDF documents and images together - in any combination
- Ask questions and get answers from all uploaded documents
- Generate Mind Map from document content
- Generate Flowchart from document content
- Works with both text PDFs and scanned / image-based documents

## 📸 Screenshots

### 1. Upload Multiple PDFs + Images & Chat
![Upload_Chat](output/files_upload_qa.png)

### 2. Auto Mind Map
![Mind Map](output/mind_map.png)

### 3. Auto Flowchart
![Flowchart](output/flow_chart.png)

## 🛠️ Tools & Tech Used

**Language & Backend:**
Python, Flask, REST APIs

**LLM & RAG:**
LangChain, RAG, Ollama, Context-Based Question Answering

**Embeddings & Vector Store:**
Sentence Transformers, Semantic Search, FAISS, ChromaDB

**Document AI:**
PyMuPDF, PDF Text Extraction, Tesseract OCR, Multiple PDF / Image Uploads

**Visualization:**
Graphviz, Mind-Map Generation, Flowchart Generation

**Tools:**
Git, GitHub, VS Code

## ⚙️ How It Works

1. **Upload:** User uploads multiple PDFs and images in any combination
2. **Text Extraction:** PyMuPDF for PDFs, Tesseract OCR for image-based text
3. **Retrieval:** Text converted to embeddings, relevant context retrieved from vector store
4. **Answer:** Ollama local LLM generates answer grounded in retrieved document content
5. **Visualize:** Graphviz renders Mind Map and Flowchart from extracted information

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

##🚀 How to Run
```bash
pip install -r requirements.txt
python app.py
```
Open in browser: http://127.0.0.1:5000

**Note**: Ollama must be installed and running locally for chat to work.

##🎯 What I Learned

- Building retrieval-based question-answering workflow
- Handling multiple PDFs + Images together in one project
- Local LLM integration with Ollama
- Organising app into modular components for PDF reading, chatbot, vector storage, mind-map and flowchart generation

---
Built by Bettam Anand | B.Tech CSE (Data Science)
