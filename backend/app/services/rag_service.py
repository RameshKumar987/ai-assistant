import os
import json
from typing import List, Dict, Any
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.docstore.document import Document
from app.core.config import settings

# Configuration
DATA_PATH = settings.DATA_PATH
CHROMA_PATH = settings.CHROMA_PATH
EMBEDDING_MODEL = settings.EMBEDDING_MODEL

class RAGService:
    def __init__(self):
        # Initialize embeddings
        self.embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
        self.vector_db = None
        self._initialize_db()

    def _initialize_db(self):
        """Initializes ChromaDB with the dataset if it doesn't exist."""
        if not os.path.exists(CHROMA_PATH):
            os.makedirs(CHROMA_PATH)
        
        # Load dataset
        with open(DATA_PATH, "r") as f:
            data = json.load(f)
        
        documents = []
        for entry in data:
            # Combine query and response for context
            content = f"Query: {entry['user_query']}\nResponse: {entry['expected_response']}"
            metadata = {
                "intent": entry.get("intent", ""),
                "category": entry.get("category", "")
            }
            documents.append(Document(page_content=content, metadata=metadata))
        
        # Create Vector Store
        print(f"Creating vector store at {CHROMA_PATH} with {len(documents)} documents...")
        self.vector_db = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            persist_directory=CHROMA_PATH
        )
        print("Vector store created successfully.")

    def query(self, user_text: str, k: int = 3) -> List[Document]:
        """Retrieves relevant context from ChromaDB."""
        if not self.vector_db:
            self.vector_db = Chroma(persist_directory=CHROMA_PATH, embedding_function=self.embeddings)
        
        results = self.vector_db.similarity_search(user_text, k=k)
        return results

# Singleton instance
rag_service = RAGService()

if __name__ == "__main__":
    # Test the service
    test_query = "how to book an ambulance?"
    results = rag_service.query(test_query)
    print(f"\nTest Query: {test_query}")
    for res in results:
        print(f"--- Result ---\n{res.page_content}\n")
