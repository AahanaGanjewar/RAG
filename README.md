# 📄 PDF Question Answering System using RAG

This project implements a **Retrieval Augmented Generation (RAG)** pipeline that allows users to **ask questions about a PDF document**.
The system processes the document, stores semantic embeddings in a vector database, retrieves relevant context for a user query, and generates answers using a local LLM.

The application demonstrates the **end-to-end architecture of modern GenAI systems** used in production environments.

---

# 🚀 Features

* 📄 Upload and process any PDF document
* 🔍 Semantic search over document content
* 🧠 Local embeddings using Sentence Transformers
* ⚡ Fast similarity search using FAISS
* 🤖 Answer generation using a local LLM via Ollama
* 🌐 Interactive UI built with Gradio
* 🔒 Fully local pipeline (no external APIs required)

---

# 🧠 System Architecture

```
PDF Document
     │
     ▼
Document Loader
(PyPDFLoader)
     │
     ▼
Text Chunking
(RecursiveCharacterTextSplitter)
     │
     ▼
Embeddings
(Sentence Transformers)
     │
     ▼
Vector Database
(FAISS)
     │
     ▼
User Question
     │
     ▼
Similarity Search
Top-K Relevant Chunks
     │
     ▼
Prompt + Context
     │
     ▼
LLM (Ollama)
     │
     ▼
Generated Answer
```

---

# 🛠 Tech Stack

| Component       | Tool                  |
| --------------- | --------------------- |
| LLM             | Ollama                |
| Framework       | LangChain             |
| Vector Database | FAISS                 |
| Embeddings      | Sentence Transformers |
| UI              | Gradio                |
| Document Loader | PyPDF                 |

---

# 📂 Project Structure

```
RAG/
│
├── data/
│   └── ml_book.pdf
│
├── embeddings/
│   ├── index.faiss
│   └── index.pkl
│
├── src/
│   └── ingest.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone <repo-url>
cd RAG
```

---

### 2️⃣ Create a virtual environment

```
python -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install dependencies

```
pip install langchain
pip install langchain-community
pip install langchain-text-splitters
pip install sentence-transformers
pip install faiss-cpu
pip install pypdf
pip install gradio
pip install ollama
```

---

# 🤖 Install and Run Ollama

Install Ollama and download a model.

```
ollama pull llama3
```

Start the Ollama server:

```
ollama serve
```

---

# 📥 Ingestion Pipeline

Run the ingestion script to process the PDF and build the vector database.

```
python src/ingest.py
```

This performs:

1. Load PDF
2. Split document into chunks
3. Generate embeddings
4. Store embeddings in FAISS

Output:

```
embeddings/
   index.faiss
   index.pkl
```

---

# ▶️ Run the Application

Start the Gradio app:

```
python app.py
```

Open the interface:

```
http://127.0.0.1:7860
```

Ask questions about the PDF.

Example:

```
What is supervised learning?
Explain gradient descent
What is bias variance tradeoff?
```

---

# 📊 RAG Pipeline Explained

### 1️⃣ Document Ingestion

The PDF is loaded and converted into text.

### 2️⃣ Chunking

Documents are split into smaller segments to improve retrieval.

```
chunk_size = 500
chunk_overlap = 100
```

### 3️⃣ Embeddings

Each chunk is converted into a numerical vector representation.

### 4️⃣ Vector Database

Embeddings are stored in FAISS for efficient similarity search.

### 5️⃣ Retrieval

User questions are embedded and compared to stored vectors.

### 6️⃣ Generation

Relevant chunks are injected into the LLM prompt to produce grounded answers.

---

# 🧪 Example Query Flow

```
User Question
     ↓
Embedding
     ↓
FAISS Similarity Search
     ↓
Top 3 Relevant Chunks
     ↓
Prompt to LLM
     ↓
Generated Answer
```

---

# 🧠 Key Concepts Demonstrated

* Retrieval Augmented Generation (RAG)
* Semantic embeddings
* Vector similarity search
* Context grounding for LLMs
* Chunking strategies for long documents
* Local LLM inference

---

# 🚀 Future Improvements

Potential enhancements for a production-grade system:

* Source citation with page numbers
* Multi-query retrieval
* Hybrid search (BM25 + vector search)
* Response streaming
* Reranking retrieved chunks
* Support for multiple PDFs

---

# 📚 Learning Outcome

This project demonstrates how modern GenAI applications combine:

* **information retrieval**
* **vector databases**
* **LLMs**

to build intelligent document-question answering systems.

---

# 👩‍💻 Author

Aahana Ganjewar
