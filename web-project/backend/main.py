import sys
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware

# Add shared directory to path to import lead_converter
sys.path.append('/home/team/shared')
try:
    from lead_converter import handle_inquiry
except ImportError:
    # Fallback if lead_converter is not found or has issues
    def handle_inquiry(message, name=None, phone=None):
        return "Lead conversion logic is currently unavailable. Please contact the clinic directly at 078709 98505."

app = FastAPI()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    name: Optional[str] = None
    phone: Optional[str] = None

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        response = handle_inquiry(request.message, request.name, request.phone)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
