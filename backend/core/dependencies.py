from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from .database import get_db
from .security import verify_token
from models.teacher import Teacher

security = HTTPBearer()

async def get_current_teacher(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> Teacher:
    """Get current authenticated teacher"""
    
    # Verify token and get email
    email = verify_token(credentials.credentials)
    
    # Get teacher from database
    teacher = db.query(Teacher).filter(Teacher.email == email).first()
    if teacher is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher not found"
        )
    
    if not teacher.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive teacher account"
        )
    
    return teacher