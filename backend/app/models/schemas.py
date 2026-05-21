from pydantic import BaseModel
import time

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str
    intent: str
    is_emergency: bool
    category: str
    timestamp: float = time.time()
