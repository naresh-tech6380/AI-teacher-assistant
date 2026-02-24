from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from models.assignment import DifficultyLevel, AssignmentType

class AssignmentBase(BaseModel):
    title: str
    subject: str
    topic: str
    assignment_type: AssignmentType
    difficulty_level: DifficultyLevel
    instructions: Optional[str] = None
    estimated_time_minutes: Optional[int] = None

class AssignmentCreate(AssignmentBase):
    pass

class AssignmentGenerate(BaseModel):
    subject: str
    topic: str
    assignment_type: AssignmentType
    difficulty_level: DifficultyLevel
    additional_requirements: Optional[str] = None
    estimated_time_minutes: Optional[int] = 60

class AssignmentResponse(AssignmentBase):
    id: int
    content: str
    teacher_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True