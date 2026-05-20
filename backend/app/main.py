import os
import sys

# Add the backend directory to sys.path to resolve 'app' module imports
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import time

from app.core.config import settings
from app.api.chat import router as chat_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Backend for handling ambulance queries, health guidance, and RAG-based AI chat.",
    version=settings.API_VERSION
)

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(chat_router, prefix="/api/v1")

# Legacy route for frontend compatibility
app.include_router(chat_router)

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "GoAid AI Backend", "timestamp": time.time()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=settings.PORT)
