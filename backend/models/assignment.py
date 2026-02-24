from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from core.database import Base

class DifficultyLevel(str, enum.Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

class AssignmentType(str, enum.Enum):
    HOMEWORK = "homework"
    PROJECT = "project"
    QUIZ = "quiz"
    ESSAY = "essay"

class Assignment(Base):
    __tablename__ = "assignments"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    subject = Column(String, nullable=False)
    topic = Column(String, nullable=False)
    assignment_type = Column(Enum(AssignmentType), nullable=False)
    difficulty_level = Column(Enum(DifficultyLevel), nullable=False)
    content = Column(Text, nullable=False)
    instructions = Column(Text, nullable=True)
    estimated_time_minutes = Column(Integer, nullable=True)
    
    # Foreign key to teacher
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=False)
    teacher = relationship("Teacher")
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())