from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
import uvicorn

from api.routes import auth, teachers, assignments, question_papers, ai_tools
from core.config import settings
from core.database import engine, Base
from core.dependencies import get_current_teacher

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Teacher Assistant API",
    description="AI-powered chatbot for teacher assistance",
    version="1.0.0"
)

# CORS middleware - Allow all origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(teachers.router, prefix="/api/teachers", tags=["Teachers"])
app.include_router(assignments.router, prefix="/api/assignments", tags=["Assignments"])
app.include_router(question_papers.router, prefix="/api/question-papers", tags=["Question Papers"])
app.include_router(ai_tools.router, prefix="/api/ai", tags=["AI Tools"])

@app.get("/")
async def root():
    return {"message": "AI Teacher Assistant API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )