from fastapi import APIRouter, Depends, HTTPException, Response, Cookie
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.database import get_db
from app.models.database import User, Progress, Session, Lesson
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import secrets

router = APIRouter(prefix="/api/users", tags=["users"])

# In-memory session storage (in production, use Redis or database)
active_sessions = {}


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


@router.post("/login")
async def login(user: UserCreate, response: Response, db: AsyncSession = Depends(get_db)):
    """Login or create user and start session"""
    # Try to find existing user by name
    result = await db.execute(select(User).where(User.name == user.name))
    existing_user = result.scalar_one_or_none()
    
    if existing_user:
        current_user = existing_user
    else:
        # Create new user
        current_user = User(name=user.name, age=user.age)
        db.add(current_user)
        await db.commit()
        await db.refresh(current_user)
    
    # Create session
    session_id = secrets.token_urlsafe(32)
    active_sessions[session_id] = current_user.id
    
    # Set cookie
    response.set_cookie(
        key="session_id",
        value=session_id,
        httponly=True,
        max_age=7*24*60*60,  # 7 days
        samesite='lax',
        secure=False  # Set to True in production with HTTPS
    )
    
    return {
        "id": current_user.id,
        "name": current_user.name,
        "age": current_user.age,
        "created_at": current_user.created_at
    }


@router.post("/logout")
async def logout(response: Response, session_id: Optional[str] = Cookie(None)):
    """Logout user and end session"""
    if session_id and session_id in active_sessions:
        del active_sessions[session_id]
    
    response.delete_cookie("session_id")
    return {"message": "Logged out successfully"}


@router.get("/me")
async def get_current_user(
    session_id: Optional[str] = Cookie(None),
    db: AsyncSession = Depends(get_db)
):
    """Get current logged in user"""
    if not session_id or session_id not in active_sessions:
        return {"user": None}
    
    user_id = active_sessions[session_id]
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        return {"user": None}
    
    return {
        "user": {
            "id": user.id,
            "name": user.name,
            "age": user.age,
            "created_at": user.created_at
        }
    }


@router.get("/{user_id}/progress")
async def get_user_progress(user_id: int, db: AsyncSession = Depends(get_db)):
    """Get user's learning progress with statistics"""
    # Get all progress
    result = await db.execute(
        select(Progress, Lesson).join(Lesson).where(Progress.user_id == user_id)
    )
    
    progress_data = []
    total_completed = 0
    total_score = 0
    category_stats = {}
    
    for progress, lesson in result:
        progress_data.append({
            "lesson_id": lesson.id,
            "lesson_title": lesson.title,
            "category": lesson.category,
            "completed": progress.completed,
            "score": progress.score
        })
        
        if progress.completed == 100:
            total_completed += 1
        
        total_score += progress.score
        
        # Category stats
        if lesson.category not in category_stats:
            category_stats[lesson.category] = {"completed": 0, "total": 0, "avg_score": 0}
        category_stats[lesson.category]["total"] += 1
        if progress.completed == 100:
            category_stats[lesson.category]["completed"] += 1
        category_stats[lesson.category]["avg_score"] += progress.score
    
    # Calculate averages
    for cat in category_stats:
        if category_stats[cat]["total"] > 0:
            category_stats[cat]["avg_score"] /= category_stats[cat]["total"]
            category_stats[cat]["completion_rate"] = round(
                (category_stats[cat]["completed"] / category_stats[cat]["total"]) * 100
            )
    
    # Get total lessons
    total_lessons_result = await db.execute(select(func.count(Lesson.id)))
    total_lessons = total_lessons_result.scalar()
    
    return {
        "progress": progress_data,
        "statistics": {
            "total_lessons": total_lessons,
            "completed_lessons": total_completed,
            "completion_percentage": round((total_completed / total_lessons * 100) if total_lessons > 0 else 0),
            "average_score": round(total_score / len(progress_data)) if progress_data else 0,
            "category_stats": category_stats
        }
    }
