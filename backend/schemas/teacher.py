from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class TeacherBase(BaseModel):
    email: EmailStr
    full_name: str
    department: Optional[str] = None
    subject_specialization: Optional[str] = None

class TeacherCreate(TeacherBase):
    password: str

class TeacherUpdate(BaseModel):
    full_name: Optional[str] = None
    department: Optional[str] = None
    subject_specialization: Optional[str] = None

class TeacherResponse(TeacherBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class TeacherLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None