from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from core.database import get_db
from models.assignment import Assignment
from schemas.assignment import AssignmentCreate, AssignmentResponse, AssignmentGenerate
from services.ai_service import ai_service

router = APIRouter()

# Fake teacher ID for single-user mode
FAKE_TEACHER_ID = 1

@router.post("/generate", response_model=AssignmentResponse)
async def generate_assignment(
    request: AssignmentGenerate,
    db: Session = Depends(get_db)
):
    """Generate assignment using AI"""
    
    try:
        # Generate assignment content using AI
        content = await ai_service.generate_assignment(request)
        
        # Create assignment record
        db_assignment = Assignment(
            title=f"{request.subject} - {request.topic} {request.assignment_type.value.title()}",
            subject=request.subject,
            topic=request.topic,
            assignment_type=request.assignment_type,
            difficulty_level=request.difficulty_level,
            content=content,
            instructions=request.additional_requirements,
            estimated_time_minutes=request.estimated_time_minutes,
            teacher_id=FAKE_TEACHER_ID
        )
        
        db.add(db_assignment)
        db.commit()
        db.refresh(db_assignment)
        
        return db_assignment
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate assignment: {str(e)}"
        )

@router.get("/", response_model=List[AssignmentResponse])
async def get_assignments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all assignments"""
    
    assignments = db.query(Assignment).offset(skip).limit(limit).all()
    
    return assignments

@router.get("/{assignment_id}", response_model=AssignmentResponse)
async def get_assignment(
    assignment_id: int,
    db: Session = Depends(get_db)
):
    """Get specific assignment"""
    
    assignment = db.query(Assignment).filter(
        Assignment.id == assignment_id
    ).first()
    
    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assignment not found"
        )
    
    return assignment

@router.delete("/{assignment_id}")
async def delete_assignment(
    assignment_id: int,
    db: Session = Depends(get_db)
):
    """Delete assignment"""
    
    assignment = db.query(Assignment).filter(
        Assignment.id == assignment_id
    ).first()
    
    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assignment not found"
        )
    
    db.delete(assignment)
    db.commit()
    
    return {"message": "Assignment deleted successfully"}
