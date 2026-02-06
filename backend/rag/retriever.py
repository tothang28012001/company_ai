from backend.vectorstore.faiss_store import FAISSVectorStore
from backend.core.config import settings

class Retriever:
    def __init__(self):
        self.vector_store = FAISSVectorStore()
        # Attempt to load existing index on startup
        self.vector_store.load_local(settings.VECTOR_STORE_PATH)

    def retrieve(self, query: str, k: int = 3) -> str:
        """
        Retrieves relevant context from FAISS.
        Returns a formatted string of context.
        """
        results = self.vector_store.search(query, k=k)
        
        if not results:
            return ""

        # Format context for the LLM
        context_str = ""
        for res in results:
            context_str += f"-- Source: {res['source']} --\n{res['content']}\n\n"
        
        return context_str