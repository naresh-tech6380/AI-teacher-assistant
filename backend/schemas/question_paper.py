from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List, Dict, Any
from models.question_paper import ExamType

class QuestionPaperBase(BaseModel):
    title: str
    subject: str
    exam_type: ExamType
    duration_minutes: int
    total_marks: int
    instructions: Optional[str] = None
    topics_covered: Optional[List[str]] = None

class QuestionPaperCreate(QuestionPaperBase):
    questions: List[Dict[str, Any]]

class QuestionPaperGenerate(BaseModel):
    subject: str
    exam_type: ExamType
    duration_minutes: int
    total_marks: int
    topics_covered: List[str]
    question_distribution: Dict[str, int] = {
        "mcq": 10,
        "short_answer": 5,
        "long_answer": 2
    }
    additional_requirements: Optional[str] = None

class QuestionPaperResponse(QuestionPaperBase):
    id: int
    questions: List[Dict[str, Any]]
    teacher_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True