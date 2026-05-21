import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    PROJECT_NAME = "GoAid AI Emergency Assistant"
    API_VERSION = "1.0.0"
    
    HUGGINGFACE_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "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")
    MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.1-8b-instant")
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    
    # Paths (backend is the root)
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DATA_PATH = os.path.join(BASE_DIR, "data", "dataset.json")
    CHROMA_PATH = os.path.join(BASE_DIR, "rag")
    
    # Server
    PORT = int(os.getenv("PORT", 8000))
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"

settings = Config()
