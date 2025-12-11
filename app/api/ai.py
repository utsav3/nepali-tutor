from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from app.services.ai_service import chat_with_ai_tutor, get_lesson_content_with_ai

router = APIRouter(prefix="/api/ai", tags=["ai"])


class ChatMessage(BaseModel):
    message: str
    conversation_history: Optional[List[dict]] = None


class ChatResponse(BaseModel):
    response: str
    success: bool


class GenerateLessonRequest(BaseModel):
    lesson_title: str
    level: int = 1


@router.post("/chat", response_model=ChatResponse)
async def chat(chat_message: ChatMessage):
    """Chat with the AI tutor"""
    try:
        response = await chat_with_ai_tutor(
            chat_message.message,
            chat_message.conversation_history
        )
        return ChatResponse(response=response, success=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-lesson")
async def generate_lesson(request: GenerateLessonRequest):
    """Generate lesson content using AI"""
    try:
        content = await get_lesson_content_with_ai(
            request.lesson_title,
            request.level
        )
        return {"content": content, "success": True}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/test")
async def test_ai():
    """Test if AI service is configured"""
    from app.config import get_settings
    settings = get_settings()
    
    if not settings.openai_api_key or settings.openai_api_key == "your_openai_api_key_here":
        return {
            "configured": False,
            "message": "OpenAI API key not configured. Please add it to your .env file."
        }
    
    return {
        "configured": True,
        "message": "AI service is ready!"
    }
