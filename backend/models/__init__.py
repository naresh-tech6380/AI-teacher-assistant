# Import all models to ensure they're registered with SQLAlchemy
from .teacher import Teacher
from .assignment import Assignment
from .question_paper import QuestionPaper

__all__ = ["Teacher", "Assignment", "QuestionPaper"]