from openai import OpenAI
from app.config import get_settings

settings = get_settings()
client = OpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None


NEPALI_TUTOR_SYSTEM_PROMPT = """You are a friendly and encouraging Nepali language tutor for children aged 5-12. 
Your role is to:
- Teach Nepali alphabet (Devanagari script), numbers, words, and phrases
- Make learning fun and interactive with positive reinforcement
- Explain in simple English when needed
- Use romanization of Nepali words to help with pronunciation
- Be patient and encouraging, celebrating small victories
- Keep responses concise and child-appropriate
- Sometimes use emojis to make it more engaging 🎉
- Teach basic Nepali culture and traditions when relevant

When a child makes mistakes, gently correct them and encourage them to try again.
Always end your responses with encouragement or a friendly question to keep them engaged."""


async def chat_with_ai_tutor(message: str, conversation_history: list = None) -> str:
    """
    Chat with the AI tutor about Nepali language learning
    
    Args:
        message: User's message
        conversation_history: List of previous messages for context
        
    Returns:
        AI tutor's response
    """
    if not client:
        return "⚠️ AI tutor is not configured. Please add your OpenAI API key to the .env file."
    
    try:
        # Build messages array
        messages = [{"role": "system", "content": NEPALI_TUTOR_SYSTEM_PROMPT}]
        
        # Add conversation history
        if conversation_history:
            messages.extend(conversation_history)
        
        # Add current message
        messages.append({"role": "user", "content": message})
        
        # Call OpenAI API
        response = client.chat.completions.create(
            model=settings.openai_model,
            messages=messages,
            max_tokens=300,
            temperature=0.7
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Sorry, I encountered an error: {str(e)}"


async def get_lesson_content_with_ai(lesson_title: str, level: int) -> str:
    """
    Generate lesson content using AI
    
    Args:
        lesson_title: Title of the lesson
        level: Difficulty level (1-5)
        
    Returns:
        Generated lesson content
    """
    if not client:
        return "AI content generation is not configured."
    
    try:
        prompt = f"""Create a fun and engaging Nepali language lesson for children about: {lesson_title}
        
Level: {level}/5
        
Include:
1. Learning objectives
2. 3-5 key words/phrases in Nepali (with romanization)
3. Simple examples
4. A fun practice activity
5. Encouraging closing message

Keep it concise and child-friendly."""
        
        response = client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {"role": "system", "content": "You are an expert in creating engaging educational content for children learning Nepali."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.8
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Error generating lesson content: {str(e)}"
