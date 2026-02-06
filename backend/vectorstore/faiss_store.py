import os
import faiss
import numpy as np
import pickle
import requests
import time
from typing import List, Dict
from backend.core.config import settings

class FAISSVectorStore:
    def __init__(self):
        self.index = None
        self.metadata = []
        self.dimension = 384  # BGE-Small is also 384 dimensions
        
        # --- URL FIX ---
        # We use the standard Router URL for models.
        # Since we switched to BAAI/bge-small-en-v1.5, this endpoint 
        # correctly returns embeddings instead of expecting sentence pairs.
        self.api_url = f"https://router.huggingface.co/hf-inference/models/{settings.HF_EMBEDDING_MODEL}"
        self.headers = {"Authorization": f"Bearer {settings.HF_TOKEN}"}

    def _get_embeddings(self, texts: List[str]) -> np.ndarray:
        if not settings.HF_TOKEN:
            raise ValueError("HF_TOKEN is missing. Please add it to your .env or Render environment.")

        for attempt in range(5):
            try:
                response = requests.post(
                    self.api_url, 
                    headers=self.headers, 
                    json={"inputs": texts, "options": {"wait_for_model": True}}
                )
                
                # Handle Model Loading (Cold Start)
                if response.status_code == 503:
                    print(f"Model is loading... waiting (Attempt {attempt+1}/5)")
                    time.sleep(5)
                    continue
                
                if response.status_code != 200:
                    print(f"API Error {response.status_code}: {response.text}")
                    # Stop if it's a permission/request error (401, 400, 422)
                    if response.status_code in [400, 401, 403, 422]: break
                    time.sleep(2)
                    continue
                
                data = response.json()
                
                # Handle various API return formats
                if isinstance(data, list) and len(data) > 0:
                    # Case A: List of vectors (Standard)
                    if isinstance(data[0], list):
                        return np.array(data, dtype="float32")
                    # Case B: Single vector (Single input)
                    elif isinstance(data[0], float):
                        return np.array([data], dtype="float32")
                
                # Case C: Nested Tensor format
                if isinstance(data, list) and len(data) > 0 and isinstance(data[0], list) and isinstance(data[0][0], list):
                     flat_data = [item[0] for item in data]
                     return np.array(flat_data, dtype="float32")

                print(f"Unexpected API response format: {str(data)[:100]}")
                
            except Exception as e:
                print(f"Attempt {attempt+1} failed: {e}")
                time.sleep(2)
        
        raise Exception("Failed to generate embeddings from Hugging Face API")

    def create_index(self, chunks: List[Dict[str, str]]):
        if not chunks: return
        texts = [chunk['content'] for chunk in chunks]
        print(f"Generating embeddings via API for {len(texts)} chunks...")
        
        all_embeddings = []
        batch_size = 20
        
        for i in range(0, len(texts), batch_size):
            batch = texts[i : i + batch_size]
            print(f"Processing batch {i} to {i+len(batch)}...")
            try:
                batch_emb = self._get_embeddings(batch)
                all_embeddings.append(batch_emb)
            except Exception as e:
                print(f"Failed to process batch {i}: {e}")
                return
        
        if not all_embeddings: return

        embeddings = np.vstack(all_embeddings)
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(embeddings)
        self.metadata = chunks
        print("Index created successfully.")

    def search(self, query: str, k: int = 3) -> List[Dict]:
        if not self.index: return []
        try:
            query_vector = self._get_embeddings([query])
            distances, indices = self.index.search(query_vector, k)
            results = []
            for i, idx in enumerate(indices[0]):
                if idx != -1 and idx < len(self.metadata):
                    res = self.metadata[idx]
                    res['score'] = float(distances[0][i])
                    results.append(res)
            return results
        except Exception as e:
            print(f"Search failed: {e}")
            return []

    def save_local(self, path: str):
        if self.index is None: raise ValueError("Index is empty")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        faiss.write_index(self.index, path)
        meta_path = path + ".meta"
        with open(meta_path, "wb") as f: pickle.dump(self.metadata, f)

    def load_local(self, path: str):
        if not os.path.exists(path): return
        self.index = faiss.read_index(path)
        meta_path = path + ".meta"
        with open(meta_path, "rb") as f: self.metadata = pickle.load(f)