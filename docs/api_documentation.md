# API Documentation

The GoAid AI Emergency backend exposes standard HTTP REST connections wrapped heavily behind a FastAPI Gateway.

---

## 1. POST `/api/v1/chat`
The core engine for conversational interactions and RAG-augmented generation.

**Request Body (JSON):**
```json
{
  "message": "What should I do if someone fainted?",
  "user_id": "anonymous"
}
```

**Response (JSON):**
Returns a structured payload containing LLM Generation alongside detected intent logic.
```json
{
  "response": "Please check if they are breathing. If yes, lay them on their side in the recovery position. Need an ambulance?",
  "intent": "general_query",
  "is_emergency": false,
  "category": "health",
  "timestamp": 1700412850.123
}
```

---

## 2. POST `/api/v1/voice-chat`
Direct interface connecting web `MediaRecorder` audio blobs with Groq Whisper-V3 capabilities.

**Request Forms (multipart/form-data):**
- `audio`: An audio file (`UploadFile`) representation (e.g., `.m4a`, `.webm`, `.wav`).

**Response (JSON):**
Returns lightning-fast transcriptions.
```json
{
  "text": "Call an ambulance to MG Road"
}
```

---

## 3. GET `/health`
Monitoring Ping for Dev-Ops load balancers.

**Response (JSON):**
```json
{
  "status": "healthy", 
  "service": "GoAid AI Backend",
  "timestamp": 1700412899.987
}
```

---

*Note: All APIs expect proper CORS handshakes handled centrally via `CORSMiddleware` in FastAPI initialized in `main.py`.*
