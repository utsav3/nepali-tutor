from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
import uvicorn

from app.config import get_settings
from app.database import init_db
from app.api import lessons, users, ai, voice, games
from app.seed_data import seed_lessons


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup
    print("🚀 Starting Nepali Language Tutor...")
    await init_db()
    await seed_lessons()
    print("✅ Database initialized and seeded!")
    yield
    # Shutdown
    print("👋 Shutting down...")


# Initialize FastAPI app
app = FastAPI(
    title="Nepali Language Tutor",
    description="AI-powered Nepali language learning app for kids",
    version="1.0.0",
    lifespan=lifespan
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Include routers
app.include_router(lessons.router)
app.include_router(users.router)
app.include_router(ai.router)
app.include_router(voice.router)
app.include_router(games.router)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/lesson/{lesson_id}", response_class=HTMLResponse)
async def lesson_page(request: Request, lesson_id: int):
    """Individual lesson page"""
    return templates.TemplateResponse("lesson.html", {"request": request, "lesson_id": lesson_id})


@app.get("/chat", response_class=HTMLResponse)
async def chat_page(request: Request):
    """AI Tutor chat page"""
    return templates.TemplateResponse("chat.html", {"request": request})


@app.get("/games", response_class=HTMLResponse)
async def games_page(request: Request):
    """Interactive games page"""
    return templates.TemplateResponse("games.html", {"request": request})


@app.get("/progress", response_class=HTMLResponse)
async def progress_page(request: Request):
    """Progress dashboard page"""
    return templates.TemplateResponse("progress.html", {"request": request})


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "app": "Nepali Language Tutor"}


if __name__ == "__main__":
    settings = get_settings()
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
