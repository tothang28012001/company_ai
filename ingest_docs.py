"""
Standalone script to ingest documents from data/raw_docs
and save the vector index locally.
"""
import sys
import os

# Ensure backend is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.core.config import settings
from backend.ingest.loaders import DocumentLoader
from backend.ingest.chunker import TextChunker
from backend.vectorstore.faiss_store import FAISSVectorStore

def main():
    print("=== Starting Ingestion Process ===")
    
    # 1. Load Documents
    loader = DocumentLoader(settings.DATA_DIR)
    raw_docs = loader.load_documents()
    
    if not raw_docs:
        print("No documents found in data/raw_docs. Please add .txt or .pdf files.")
        return

    print(f"Loaded {len(raw_docs)} documents.")

    # 2. Chunk Documents
    chunker = TextChunker(chunk_size=500, overlap=50)
    chunked_docs = chunker.split_text(raw_docs)
    print(f"Created {len(chunked_docs)} chunks.")

    # 3. Embed and Store
    store = FAISSVectorStore()
    store.create_index(chunked_docs)
    
    # 4. Save
    # Ensure directory exists
    os.makedirs(os.path.dirname(settings.VECTOR_STORE_PATH), exist_ok=True)
    store.save_local(settings.VECTOR_STORE_PATH)
    
    print("=== Ingestion Complete ===")

if __name__ == "__main__":
    main()