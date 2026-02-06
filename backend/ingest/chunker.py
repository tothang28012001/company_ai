from typing import List, Dict

class TextChunker:
    def __init__(self, chunk_size: int = 500, overlap: int = 50):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def split_text(self, documents: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """
        Splits documents into smaller chunks for embedding.
        TODO: Implement sentence-boundary aware splitting for better quality.
        """
        chunked_docs = []

        for doc in documents:
            text = doc['content']
            source = doc['source']
            
            # Simple character-based sliding window
            start = 0
            while start < len(text):
                end = start + self.chunk_size
                chunk = text[start:end]
                
                chunked_docs.append({
                    "id": f"{source}_{start}",
                    "source": source,
                    "content": chunk
                })
                
                # Move forward by chunk_size minus overlap
                start += (self.chunk_size - self.overlap)
        
        return chunked_docs