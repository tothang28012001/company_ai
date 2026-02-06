import os
import faiss
import numpy as np
import pickle
from typing import List, Dict
from sentence_transformers import SentenceTransformer
from backend.core.config import settings

class FAISSVectorStore:
    def __init__(self):
        self.index = None
        self.metadata = [] # Stores mapping of index ID to text/source
        # Load embedding model
        # TODO: Move model loading to a singleton or dependency injection to avoid reload on every request
        print(f"Loading embedding model: {settings.EMBEDDING_MODEL}...")
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
        self.dimension = self.model.get_sentence_embedding_dimension()

    def create_index(self, chunks: List[Dict[str, str]]):
        """Creates a new FAISS index from document chunks."""
        texts = [chunk['content'] for chunk in chunks]
        
        # Generate Embeddings
        print("Generating embeddings...")
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        
        # Initialize FAISS
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(embeddings)
        self.metadata = chunks
        
        print(f"Index created with {len(chunks)} chunks.")

    def save_local(self, path: str):
        """Saves index and metadata to disk."""
        if self.index is None:
            raise ValueError("Index is empty, cannot save.")
        
        # Save FAISS index
        faiss.write_index(self.index, path)
        
        # Save metadata
        meta_path = path + ".meta"
        with open(meta_path, "wb") as f:
            pickle.dump(self.metadata, f)
        print(f"Index saved to {path}")

    def load_local(self, path: str):
        """Loads index and metadata from disk."""
        if not os.path.exists(path):
            print("No existing vector store found.")
            return

        self.index = faiss.read_index(path)
        meta_path = path + ".meta"
        with open(meta_path, "rb") as f:
            self.metadata = pickle.load(f)
        print("Vector store loaded successfully.")

    def search(self, query: str, k: int = 3) -> List[Dict]:
        """Searches the index for query."""
        if not self.index:
            return []

        query_vector = self.model.encode([query], convert_to_numpy=True)
        distances, indices = self.index.search(query_vector, k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1 and idx < len(self.metadata):
                res = self.metadata[idx]
                res['score'] = float(distances[0][i])
                results.append(res)
        
        return results