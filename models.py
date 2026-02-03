"""
Pydantic models for Student Management System
Demonstrates data validation and serialization
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum


class GradeLevel(str, Enum):
    """Enum for student grade levels"""
    FRESHMAN = "freshman"
    SOPHOMORE = "sophomore"
    JUNIOR = "junior"
    SENIOR = "senior"
    GRADUATE = "graduate"


class StudentBase(BaseModel):
    """Base model with common attributes"""
    name: str = Field(..., min_length=2, max_length=100, description="Student's full name")
    email: str = Field(..., description="Student's email address")
    age: int = Field(..., ge=16, le=100, description="Student's age")
    grade_level: GradeLevel = Field(..., description="Student's grade level")


class StudentCreate(StudentBase):
    """Model for creating a new student"""
    password: str = Field(..., min_length=6, description="Student password")


class StudentUpdate(BaseModel):
    """Model for updating student information"""
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[str] = None
    age: Optional[int] = Field(None, ge=16, le=100)
    grade_level: Optional[GradeLevel] = None


class StudentResponse(StudentBase):
    """Model for student response (excludes password)"""
    id: int
    created_at: datetime
    is_active: bool = True
    
    class Config:
        from_attributes = True


class StudentLogin(BaseModel):
    """Model for student login"""
    email: str
    password: str


class Token(BaseModel):
    """Model for authentication token"""
    access_token: str
    token_type: str = "bearer"
