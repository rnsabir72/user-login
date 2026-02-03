"""
Student Management System API
A beginner-friendly FastAPI project demonstrating OOP concepts

Run with: uvicorn main:app --reload
"""
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from datetime import datetime, timedelta
import jwt

from models import (
    StudentCreate, StudentUpdate, StudentResponse, 
    StudentLogin, Token, GradeLevel
)
from services import student_service, Student


# Configuration
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

app = FastAPI(
    title="Student Management System",
    description="A beginner-friendly API for managing student records",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def create_access_token(data: dict) -> str:
    """Create JWT token"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def get_current_student(token: str = Depends(lambda: "token")) -> Student:
    """Dependency to get current authenticated student"""
    # Simplified for demonstration
    return None


@app.get("/")
async def root():
    """Root endpoint - API welcome message"""
    return {
        "message": "Welcome to Student Management System API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now()}


@app.post("/students/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
async def create_student(student_data: StudentCreate):
    """
    Create a new student
    
    - **name**: Student's full name (2-100 characters)
    - **email**: Valid email address
    - **age**: Between 16 and 100
    - **grade_level**: One of freshman, sophomore, junior, senior, graduate
    - **password**: Minimum 6 characters
    """
    try:
        student = student_service.create_student(student_data)
        return StudentResponse(**student.to_dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/students/", response_model=List[StudentResponse])
async def get_all_students():
    """
    Get all students
    
    Returns a list of all registered students
    """
    students = student_service.get_all_students()
    return [StudentResponse(**s.to_dict()) for s in students]


@app.get("/students/{student_id}", response_model=StudentResponse)
async def get_student(student_id: int):
    """
    Get a specific student by ID
    
    - **student_id**: The unique identifier of the student
    """
    student = student_service.get_student(student_id)
    if not student:
        raise HTTPException(
            status_code=404, 
            detail=f"Student with ID {student_id} not found"
        )
    return StudentResponse(**student.to_dict())


@app.put("/students/{student_id}", response_model=StudentResponse)
async def update_student(student_id: int, update_data: StudentUpdate):
    """
    Update student information
    
    - **student_id**: The unique identifier of the student
    - **update_data**: Fields to update (all optional)
    """
    student = student_service.get_student(student_id)
    if not student:
        raise HTTPException(
            status_code=404, 
            detail=f"Student with ID {student_id} not found"
        )
    
    try:
        updated_student = student_service.update_student(student_id, update_data)
        return StudentResponse(**updated_student.to_dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(student_id: int):
    """
    Delete a student (soft delete)
    
    - **student_id**: The unique identifier of the student
    """
    student = student_service.get_student(student_id)
    if not student:
        raise HTTPException(
            status_code=404, 
            detail=f"Student with ID {student_id} not found"
        )
    
    student_service.delete_student(student_id)
    return None


@app.post("/students/{student_id}/activate", response_model=StudentResponse)
async def activate_student(student_id: int):
    """
    Reactivate a deactivated student
    
    - **student_id**: The unique identifier of the student
    """
    student = student_service.get_student(student_id)
    if not student:
        raise HTTPException(
            status_code=404, 
            detail=f"Student with ID {student_id} not found"
        )
    
    student.is_active = True
    return StudentResponse(**student.to_dict())


@app.post("/login/", response_model=Token)
async def login(login_data: StudentLogin):
    """
    Authenticate a student and return a token
    
    - **email**: Student's email address
    - **password**: Student's password
    """
    student = student_service.authenticate(login_data.email, login_data.password)
    if not student:
        raise HTTPException(
            status_code=401, 
            detail="Invalid email or password"
        )
    
    access_token = create_access_token(data={"sub": student.email})
    return Token(access_token=access_token)


@app.get("/students/grade/{grade_level}", response_model=List[StudentResponse])
async def get_students_by_grade(grade_level: GradeLevel):
    """
    Get all students by grade level
    
    - **grade_level**: Filter by grade level (freshman, sophomore, junior, senior, graduate)
    """
    all_students = student_service.get_all_students()
    filtered = [s for s in all_students if s.grade_level == grade_level]
    return [StudentResponse(**s.to_dict()) for s in filtered]


@app.get("/students/active/", response_model=List[StudentResponse])
async def get_active_students():
    """
    Get all active students
    """
    all_students = student_service.get_all_students()
    active = [s for s in all_students if s.is_active]
    return [StudentResponse(**s.to_dict()) for s in active]


# Example endpoint demonstrating OOP concept usage
@app.get("/students/{student_id}/info")
async def get_student_info(student_id: int):
    """
    Get detailed student information
    
    Demonstrates object-oriented access to student data
    """
    student = student_service.get_student(student_id)
    if not student:
        raise HTTPException(
            status_code=404, 
            detail=f"Student with ID {student_id} not found"
        )
    
    return {
        "student_info": student.to_dict(),
        "string_representation": str(student),
        "class_name": type(student).__name__,
        "attributes": vars(student)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
