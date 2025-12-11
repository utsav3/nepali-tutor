from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.database import User, Progress, Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

router = APIRouter(prefix="/api/users", tags=["users"])


class UserCreate(BaseModel):
    name: str
    age: Optional[int] = None


class UserResponse(BaseModel):
    id: int
    name: str
    age: Optional[int]
    created_at: datetime
    
    class Config:
        from_attributes = True


class UserProgressResponse(BaseModel):
    lesson_id: int
    lesson_title: str
    completed: int
    score: float


@router.post("/", response_model=UserResponse)
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    """Create a new user"""
    new_user = User(name=user.name, age=user.age)
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    
    return new_user


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    """Get user by ID"""
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user


@router.get("/{user_id}/progress")
async def get_user_progress(user_id: int, db: AsyncSession = Depends(get_db)):
    """Get user's learning progress"""
    from app.models.database import Lesson
    
    result = await db.execute(
        select(Progress, Lesson).join(Lesson).where(Progress.user_id == user_id)
    )
    
    progress_data = []
    for progress, lesson in result:
        progress_data.append({
            "lesson_id": lesson.id,
            "lesson_title": lesson.title,
            "category": lesson.category,
            "completed": progress.completed,
            "score": progress.score
        })
    
    return {"progress": progress_data}
