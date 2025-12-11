from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.voice_service import text_to_speech, get_supported_languages

router = APIRouter(prefix="/api/voice", tags=["voice"])


class TextToSpeechRequest(BaseModel):
    text: str
    lang: str = 'ne'  # Default to Nepali


@router.post("/speak")
async def speak(request: TextToSpeechRequest):
    """Convert text to speech"""
    try:
        audio_path = await text_to_speech(request.text, request.lang)
        
        if not audio_path:
            raise HTTPException(status_code=500, detail="Failed to generate speech")
        
        return {
            "success": True,
            "audio_url": audio_path
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/languages")
async def get_languages():
    """Get supported languages"""
    return {"languages": get_supported_languages()}
