from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.database import get_db
from core.dependencies import get_current_teacher
from models.teacher import Teacher
from schemas.teacher import TeacherResponse, TeacherUpdate

router = APIRouter()

@router.get("/me", response_model=TeacherResponse)
async def get_current_teacher_info(current_teacher: Teacher = Depends(get_current_teacher)):
    """Get current teacher information"""
    return current_teacher

@router.put("/me", response_model=TeacherResponse)
async def update_teacher_profile(
    teacher_update: TeacherUpdate,
    current_teacher: Teacher = Depends(get_current_teacher),
    db: Session = Depends(get_db)
):
    """Update current teacher profile"""
    
    # Update fields if provided
    if teacher_update.full_name is not None:
        current_teacher.full_name = teacher_update.full_name
    if teacher_update.department is not None:
        current_teacher.department = teacher_update.department
    if teacher_update.subject_specialization is not None:
        current_teacher.subject_specialization = teacher_update.subject_specialization
    
    db.commit()
    db.refresh(current_teacher)
    
    return current_teacher