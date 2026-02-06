# Company AI - Internal Knowledge Assistant

A Retrieval-Augmented Generation (RAG) chatbot designed to answer employee questions using *only* internal company documents.

## Project Goal
To provide accurate, non-hallucinated answers from company PDFs and text manuals using the Groq API (Llama 3) and local FAISS vector search.

## Tech Stack
- **Backend:** Python / FastAPI
- **LLM:** Groq API (Llama 3)
- **Vector DB:** FAISS (Local CPU)
- **Embeddings:** Sentence-Transformers (all-MiniLM-L6-v2)

## Setup & Installation

1. **Clone the repository**
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate