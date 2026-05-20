from fastapi import APIRouter, HTTPException, Request, UploadFile, File
from ..models.schemas import ChatRequest, ChatResponse
from ..services.ai_service import ai_service
from ..core.config import settings
import time
import requests

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Generate AI Intelligence
        result = ai_service.generate_response(request.message)
        
        return ChatResponse(
            response=result["response"],
            intent=result["intent"],
            is_emergency=result["is_emergency"],
            category=result["category"],
            timestamp=time.time()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/voice-chat")
async def voice_chat_endpoint(audio: UploadFile = File(...)):
    try:
        # We will use Groq's incredibly fast Whisper model using the same API Key
        # This replaces the need for installing local ffmpeg/openai-whisper locally
        audio_content = await audio.read()
        
        url = "https://api.groq.com/openai/v1/audio/transcriptions"
        headers = {
            "Authorization": f"Bearer {settings.GROQ_API_KEY}"
        }
        
        files = {
            "file": (audio.filename, audio_content, audio.content_type)
        }
        data = {
            "model": "whisper-large-v3"
        }
        
        response = requests.post(url, headers=headers, files=files, data=data)
        
        if response.status_code == 200:
            result = response.json()
            return {"text": result.get("text", "")}
        else:
            raise HTTPException(status_code=response.status_code, detail=response.text)
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
