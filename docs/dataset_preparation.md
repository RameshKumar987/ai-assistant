# Dataset Preparation Process

A robust Retrieval-Augmented Generation (RAG) system is strictly constrained by the quality of its underlying dataset. For GoAid AI, a synthetic generation pipeline was utilized to produce a highly curated and categorized JSON dataset.

## Generation Pipeline

### 1. Structure Definition
The target format was strictly defined in lightweight JSON architecture.
Each document contains structured key-value pairs representing domain knowledge:
```json
{
  "intent": "emergency_escalation",
  "category": "emergency",
  "user_query": "Help, my father is having a heart attack",
  "expected_response": "[EMERGENCY] Please try to keep him calm. An Advanced Life Support (ALS) ambulance is being dispatched..."
}
```
This metadata tagging (intent and category) allows the indexing engine to provide exact metadata filtering if required by the RAG orchestrator in the future.

### 2. Algorithmic Data Scaling (`generate_dataset.py`)
To prevent the cost of manually writing thousands of queries, our Python automation script initialized root core concepts (e.g., *Heart Attack, Minor Burns, BLS vs ALS Ambulance Pricing*).
- A base foundational set of 30 exact Ground-Truth Q&A blocks was handwritten to cover strict business logic and medical boundaries.
- The script automatically extrapolated linguistic permutations and padding until reaching a robust limit (110+ records) ready for ChromaDB chunking.

### 3. Embedding Vectorization
During the main server execution, `rag_service.py` intercepts the JSON array.
- It parses the strings through `sentence-transformers/all-MiniLM-L6-v2`.
- The numerical embeddings are persistently mapped to the `backend/rag` folder inside Chroma VectorDB.

### Maintaining the Knowledge Base
To update the agent, operators only need to modify `backend/data/dataset.json` and delete the `backend/rag` directory. The system will auto-reindex upon the next startup.
