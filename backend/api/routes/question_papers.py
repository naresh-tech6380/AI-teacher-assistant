from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from core.database import get_db
from models.question_paper import QuestionPaper
from schemas.question_paper import QuestionPaperCreate, QuestionPaperResponse, QuestionPaperGenerate
from services.ai_service import ai_service

router = APIRouter()

# Fake teacher ID for single-user mode
FAKE_TEACHER_ID = 1

@router.post("/generate", response_model=QuestionPaperResponse)
async def generate_question_paper(
    request: QuestionPaperGenerate,
    db: Session = Depends(get_db)
):
    """Generate question paper using AI"""
    
    try:
        # Generate question paper using AI
        ai_response = await ai_service.generate_question_paper(request)
        
        # Create question paper record
        db_question_paper = QuestionPaper(
            title=f"{request.subject} - {request.exam_type.value.title()} Exam",
            subject=request.subject,
            exam_type=request.exam_type,
            duration_minutes=request.duration_minutes,
            total_marks=request.total_marks,
            questions=ai_response["questions"],
            instructions=ai_response["instructions"],
            topics_covered=request.topics_covered,
            teacher_id=FAKE_TEACHER_ID
        )
        
        db.add(db_question_paper)
        db.commit()
        db.refresh(db_question_paper)
        
        return db_question_paper
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate question paper: {str(e)}"
        )

@router.get("/", response_model=List[QuestionPaperResponse])
async def get_question_papers(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all question papers"""
    
    question_papers = db.query(QuestionPaper).offset(skip).limit(limit).all()
    
    return question_papers

@router.get("/{paper_id}", response_model=QuestionPaperResponse)
async def get_question_paper(
    paper_id: int,
    db: Session = Depends(get_db)
):
    """Get specific question paper"""
    
    question_paper = db.query(QuestionPaper).filter(
        QuestionPaper.id == paper_id
    ).first()
    
    if not question_paper:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question paper not found"
        )
    
    return question_paper
