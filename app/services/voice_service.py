from gtts import gTTS
import tempfile
import os
from pathlib import Path


async def text_to_speech(text: str, lang: str = 'ne') -> str:
    """
    Convert text to speech and return audio file path
    
    Args:
        text: Text to convert to speech
        lang: Language code ('ne' for Nepali, 'en' for English)
        
    Returns:
        Path to the generated audio file
    """
    try:
        # Create temp directory if it doesn't exist
        temp_dir = Path("static/audio")
        temp_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate audio file with slow=True for kids (slower speech)
        # For Nepali, use the default voice which is clearer
        # For English, we can also slow it down
        tts = gTTS(text=text, lang=lang, slow=True, tld='com')
        
        # Save to file with timestamp to avoid conflicts
        import time
        filename = f"speech_{int(time.time())}.mp3"
        filepath = temp_dir / filename
        
        tts.save(str(filepath))
        
        return f"/static/audio/{filename}"
        
    except Exception as e:
        print(f"Error in text-to-speech: {str(e)}")
        return None


def get_supported_languages():
    """Return supported languages for speech"""
    return {
        'ne': 'Nepali',
        'en': 'English'
    }
