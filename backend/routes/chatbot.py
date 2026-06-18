from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.auth.permissions import get_current_user, require_permission
from backend.database import get_db
from backend.models.user import User

router = APIRouter()

class ChatMessage(BaseModel):
    message: str

class ChatResponse(BaseModel):
    id: int
    user_message: str
    bot_response: str
    timestamp: str

@router.post("/send-message", response_model=dict)
async def send_message(
    chat_msg: ChatMessage,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Send message to chatbot (END_USER and above can access)"""
    
    # This is a placeholder - integrate your LLM here
    user_message = chat_msg.message
    
    # Mock response
    bot_response = f"Echo: {user_message}"
    
    return {
        "success": True,
        "user_id": current_user.id,
        "user_message": user_message,
        "bot_response": bot_response,
        "timestamp": "2026-06-18T12:00:00Z"
    }

@router.get("/history")
async def get_chat_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's conversation history"""
    
    return {
        "user_id": current_user.id,
        "messages": [],
        "total": 0
    }
