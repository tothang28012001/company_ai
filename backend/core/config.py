import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).resolve().parent.parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

class Settings:
    PROJECT_NAME: str = "Company AI Internal Assistant"
    API_VERSION: str = "v1"
    
    # Server
    HOST: str = os.getenv("API_HOST", "0.0.0.0")
    PORT: int = int(os.getenv("API_PORT", 8000))
    
    # LLM
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    
    # Hugging Face Token
    HF_TOKEN: str = os.getenv("HF_TOKEN", "")
    # --- CHANGED MODEL HERE ---
    # We switch to BGE-Small because it defaults to Embeddings on the API, 
    # whereas MiniLM defaults to Similarity comparisons (causing errors).
    HF_EMBEDDING_MODEL: str = "BAAI/bge-small-en-v1.5"

    # Vector Store
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    VECTOR_STORE_PATH: str = str(BASE_DIR / os.getenv("VECTOR_STORE_PATH", "backend/vectorstore/faiss_index.bin"))
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2" # Fallback string, not used in API mode
    DATA_DIR: str = str(BASE_DIR / "data/raw_docs")

settings = Settings()