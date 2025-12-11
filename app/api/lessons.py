from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.database import Lesson, User, Progress
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/api/lessons", tags=["lessons"])


class LessonResponse(BaseModel):
    id: int
    title: str
    category: str
    level: int
    content: Optional[str] = None
    order_index: int
    
    class Config:
        from_attributes = True


class ProgressUpdate(BaseModel):
    lesson_id: int
    user_id: int
    completed: int
    score: float


@router.get("/", response_model=List[LessonResponse])
async def get_lessons(
    category: Optional[str] = None,
    level: Optional[int] = None,
    db: AsyncSession = Depends(get_db)
):
    """Get all lessons, optionally filtered by category or level"""
    query = select(Lesson)
    
    if category:
        query = query.where(Lesson.category == category)
    if level:
        query = query.where(Lesson.level == level)
        
    query = query.order_by(Lesson.order_index)
    
    result = await db.execute(query)
    lessons = result.scalars().all()
    
    return lessons


@router.get("/{lesson_id}", response_model=LessonResponse)
async def get_lesson(lesson_id: int, db: AsyncSession = Depends(get_db)):
    """Get a specific lesson by ID"""
    result = await db.execute(select(Lesson).where(Lesson.id == lesson_id))
    lesson = result.scalar_one_or_none()
    
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    
    return lesson


@router.post("/progress")
async def update_progress(progress: ProgressUpdate, db: AsyncSession = Depends(get_db)):
    """Update user's progress for a lesson"""
    # Check if progress record exists
    result = await db.execute(
        select(Progress).where(
            Progress.user_id == progress.user_id,
            Progress.lesson_id == progress.lesson_id
        )
    )
    existing_progress = result.scalar_one_or_none()
    
    if existing_progress:
        existing_progress.completed = progress.completed
        existing_progress.score = progress.score
    else:
        new_progress = Progress(
            user_id=progress.user_id,
            lesson_id=progress.lesson_id,
            completed=progress.completed,
            score=progress.score
        )
        db.add(new_progress)
    
    await db.commit()
    
    return {"message": "Progress updated successfully"}


@router.get("/categories/list")
async def get_categories():
    """Get all available lesson categories"""
    return {
        "categories": [
            {"id": "alphabet", "name": "Alphabet (वर्णमाला)", "icon": "🔤"},
            {"id": "numbers", "name": "Numbers (अङ्क)", "icon": "🔢"},
            {"id": "stories", "name": "Stories (कथाहरू)", "icon": "📖"},
            {"id": "words", "name": "Common Words", "icon": "📝"},
            {"id": "phrases", "name": "Phrases", "icon": "💬"},
            {"id": "colors", "name": "Colors (रङ)", "icon": "🎨"},
            {"id": "family", "name": "Family (परिवार)", "icon": "👨‍👩‍👧‍👦"},
            {"id": "animals", "name": "Animals (जनावर)", "icon": "🐘"},
            {"id": "food", "name": "Food (खाना)", "icon": "🍛"}
        ]
    }
