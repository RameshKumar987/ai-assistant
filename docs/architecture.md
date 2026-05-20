# Technical Architecture - GoAid AI

## 1. System Overview
GoAid AI is a distributed system consisting of a FastAPI backend and a Vanilla JS frontend. It uses a Retrieval-Augmented Generation (RAG) pattern to provide accurate medical and logistical assistance.

## 2. Key Components

### 2.1 Intent Detection Layer
- Scans input for high-severity keywords.
- Overrides the standard RAG pipeline if an emergency is detected.
- Provides immediate first-aid instructions.

### 2.2 RAG Pipeline
- **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2`.
- **Vector Database**: `ChromaDB`.
- **Retrieval Strategy**: Similarity search (Top-K) on a curated medical/emergency dataset.

### 2.3 AI Orchestration
- Uses LangChain to manage conversation memory and prompt templates.
- Context is dynamically injected into prompts based on vector retrieval.

### 2.4 API Layer
- **RESTful Endpoints**: `/chat` (POST), `/health` (GET).
- **Security**: CORS headers enabled for frontend access.

## 3. Workflow
1. User enters query in Frontend.
2. Backend receives query via `/chat`.
3. Intent Service checks for emergencies.
4. RAG Service fetches relevant database matches.
5. AI Service synthesizes a professional, context-aware response.
6. Response is returned to the user with intent/emergency metadata.

## 4. Scalability
- The system is Dockerized for easy deployment on AWS/Azure/GCP.
- ChromaDB can be swapped for Pinecone or Weaviate for enterprise-scale vector search.
- Mistral/Llama models can be served via TGI (Text Generation Inference) or vLLM for high throughput.
