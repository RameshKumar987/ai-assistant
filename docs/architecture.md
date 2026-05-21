# System Architecture

The architecture of **GoAid AI Emergency Assistant** is designed around modularity, scalability, and deterministic NLP handling. It utilizes the **Retrieval-Augmented Generation (RAG)** design pattern combined with custom Intent-Classification pipelines.

## High-Level Architecture Diagram
```mermaid
graph TD
    Client[User Interface / Web Client] --> |Text / Audio Blob| API[FastAPI Gateway]
    
    subgraph Backend Services
        API --> |Voice Data| Whisper[Groq Whisper API]
        Whisper --> |Transcribed Text| API
        
        API --> |Text Query| AI_Service[AI Orchestration Service]
        
        AI_Service --> Intent[Intent Service]
        Intent --> |Emergency Alert| AI_Service
        
        AI_Service --> RAG[RAG Service]
        RAG --> Embeddings[Sentence-Transformers]
        Embeddings --> ChromaDB[(Chroma Vector DB)]
        ChromaDB --> |Top-3 Context| RAG
        
        AI_Service --> Prompt[Prompt Assembler]
        Prompt --> LLM[Groq Llama-3.1-8B API]
        LLM --> |Generated Answer| AI_Service
    end
    
    AI_Service --> |Final JSON Response| Client
```

*(Direct image generated for easy viewing without Mermaid-compatible Markdown rendered platforms)*

![GoAid AI Architecture Flowchart](https://kroki.io/mermaid/svg/eNqFUk1PwkAQvfMr5qiHagwXTyYtX8GgICAcGmK2ZYDGdrfOLiJJf7yz25aqmNCk3Xb2vXmvb2dLIt_BvNsCvjppgtKErxoJhtIgbUSMcAtLjKq9FXjeAxRz_DJc9_frREGQqqgAfzIM-0IbXmEgDB7EceWauofeR1unFIj4HeUaZkifSYza7drL8lzvheI6dIURBSx3ic6RwgGpj_rDIlcnWl0sbZGQOqYkwjVYi87VCXou5X7jZY90ZOTwrfIU-kMYU7xDbUiYRMna7OqfVieW62hD4wDL5ZxW1Z12L0PaooyP4KdI5qeBizJTfxDyfS5gixbQyziCdSK3OpyhFY3Rc-FsFLGubhgN0hE7O1KZ6AbhVfkGC4yNIugG1w2nBlUhqtxrQ0exjE2cLVz0P2F-bsJyAV9rzCIOoVGodix2NHoqj3-Uikx47Zs77z74PQMMKa0MUCIfGZ--L_UB6SxUnrxmJv-YKvqJFCk8zsbPMEWdK6mxqMa-9Q3wUeyA)

## Component Breakdown

1. **Frontend Layer (HTML/CSS/Vanilla JS)**
   - Responsible for presentation and client-side device interactions (e.g., grabbing `MediaRecorder` audio streams from the microphone).
   
2. **REST API Gateway (FastAPI)**
   - Routes requests deterministically. Handles file uploads (`UploadFile`) for voice and standard JSON payloads.
   - Entry point: `backend/app/main.py`
   
3. **Intent Detection Layer**
   - Heuristic/Regex based routing defined in `intent_service.py` to deterministically block the AI from hallucinations in critical keywords (e.g., *heart attack, stroke, bleeding*). Always injects a hardcoded emergency directive header.
   
4. **Retrieval-Augmented Logic (ChromaDB + Sentence Transformers)**
   - Instead of answering completely from parametric memory, the context is extracted locally. `all-MiniLM-L6-v2` runs locally to vectorize incoming queries and performs semantic search (Cosine Similarity) against a stored local dataset.
   
5. **Generative Layer (Groq API)**
   - Uses `llama-3.1-8b-instant` over strict REST requests. The AI is fed the `System Prompt`, the `Conversation History`, and the `Retrieved Context` to confidently provide concise support.
