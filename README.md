# 🤖 RAG-Based Enterprise Sales Assistant

An AI-powered conversational assistant built using Retrieval-Augmented Generation (RAG) to accurately answer customer queries based strictly on internal company documentation.

This project demonstrates enterprise-grade AI integration inspired by modern AI SDR (Sales Development Representative) architectures used by AI startups.

---

# ✨ Key Features

- **Grounded Responses:** Uses a FAISS vector database to ensure answers are generated only from company-provided documents.
- **ChatGPT-Style Interface:** Stateful conversational UI built with Streamlit chat components.
- **Source Attribution:** Displays retrieved document chunks for transparency and explainability.
- **Optimized Performance:** Locally caches the FAISS vector index to avoid repeated document embedding generation.
- **Persistent Knowledge Base:** Automatically reloads saved embeddings on restart.
- **Production-Ready Deployment:** Fully containerized using Docker.
- **Semantic Search:** Uses transformer embeddings for accurate context retrieval.

---

# 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| Frontend | Streamlit |
| AI Orchestration | LangChain |
| LLM | Groq API (Llama 3) |
| Embeddings | Hugging Face (`all-MiniLM-L6-v2`) |
| Vector Database | FAISS |
| PDF Parsing | PyPDF |
| Containerization | Docker |

---

# 🏗️ Architecture Overview

```text
User Question
      ↓
Embedding Model
      ↓
FAISS Similarity Search
      ↓
Relevant Document Chunks
      ↓
Groq Llama 3
      ↓
Context-Aware Response
      ↓
Streamlit Chat UI