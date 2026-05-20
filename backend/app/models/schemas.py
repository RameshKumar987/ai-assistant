from pydantic import BaseModel
from typing import Optional
import time

class ChatRequest(BaseModel):
    message: str
    user_id: Optional[str] = "anonymous"

class ChatResponse(BaseModel):
    response: str
    intent: str
    is_emergency: bool
    category: str
    timestamp: float = time.time()
