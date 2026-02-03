"""
Service layer with OOP principles
Demonstrates: Classes, Inheritance, Encapsulation, Polymorphism
"""
from datetime import datetime
from typing import Dict, List, Optional
from models import StudentCreate, StudentUpdate, GradeLevel


class Student:
    """Student class representing a student entity"""
    
    def __init__(self, id: int, name: str, email: str, age: int, 
                 grade_level: GradeLevel, password: str):
        self.id = id
        self.name = name
        self.email = email
        self.age = age
        self.grade_level = grade_level
        self.password = password
        self.created_at = datetime.now()
        self.is_active = True
    
    def __str__(self):
        return f"Student(id={self.id}, name={self.name}, email={self.email})"
    
    def __repr__(self):
        return f"Student(id={self.id}, name={self.name})"
    
    def to_dict(self):
        """Convert student to dictionary"""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "age": self.age,
            "grade_level": self.grade_level.value,
            "created_at": self.created_at,
            "is_active": self.is_active
        }
    
    def update(self, update_data: StudentUpdate):
        """Update student attributes"""
        if update_data.name:
            self.name = update_data.name
        if update_data.email:
            self.email = update_data.email
        if update_data.age:
            self.age = update_data.age
        if update_data.grade_level:
            self.grade_level = update_data.grade_level


class StudentRepository:
    """
    Repository class for student data operations
    Demonstrates: Encapsulation, Abstraction
    """
    
    def __init__(self):
        self._students: Dict[int, Student] = {}
        self._id_counter = 1
    
    def create(self, student_data: StudentCreate) -> Student:
        """Create a new student"""
        student = Student(
            id=self._id_counter,
            name=student_data.name,
            email=student_data.email,
            age=student_data.age,
            grade_level=student_data.grade_level,
            password=student_data.password
        )
        self._students[student.id] = student
        self._id_counter += 1
        return student
    
    def get_by_id(self, student_id: int) -> Optional[Student]:
        """Get student by ID"""
        return self._students.get(student_id)
    
    def get_all(self) -> List[Student]:
        """Get all students"""
        return list(self._students.values())
    
    def get_by_email(self, email: str) -> Optional[Student]:
        """Get student by email"""
        for student in self._students.values():
            if student.email == email:
                return student
        return None
    
    def update(self, student_id: int, update_data: StudentUpdate) -> Optional[Student]:
        """Update a student"""
        student = self.get_by_id(student_id)
        if student:
            student.update(update_data)
            return student
        return None
    
    def delete(self, student_id: int) -> bool:
        """Delete a student (soft delete)"""
        student = self.get_by_id(student_id)
        if student:
            student.is_active = False
            return True
        return False
    
    def hard_delete(self, student_id: int) -> bool:
        """Permanently delete a student"""
        if student_id in self._students:
            del self._students[student_id]
            return True
        return False


class StudentService:
    """
    Service class for student business logic
    Demonstrates: Single Responsibility Principle, Service Layer pattern
    """
    
    def __init__(self):
        self.repository = StudentRepository()
    
    def create_student(self, student_data: StudentCreate) -> Student:
        """Business logic for creating a student"""
        # Check if email already exists
        existing = self.repository.get_by_email(student_data.email)
        if existing:
            raise ValueError("Email already registered")
        
        # Create student
        return self.repository.create(student_data)
    
    def get_student(self, student_id: int) -> Optional[Student]:
        """Get student by ID"""
        return self.repository.get_by_id(student_id)
    
    def get_all_students(self) -> List[Student]:
        """Get all students"""
        return self.repository.get_all()
    
    def update_student(self, student_id: int, update_data: StudentUpdate) -> Optional[Student]:
        """Update student with business logic"""
        student = self.repository.get_by_id(student_id)
        if not student:
            return None
        
        # Check if new email is already taken
        if update_data.email and update_data.email != student.email:
            existing = self.repository.get_by_email(update_data.email)
            if existing:
                raise ValueError("Email already registered")
        
        return self.repository.update(student_id, update_data)
    
    def delete_student(self, student_id: int) -> bool:
        """Delete student (soft delete)"""
        return self.repository.delete(student_id)
    
    def authenticate(self, email: str, password: str) -> Optional[Student]:
        """Authenticate student"""
        student = self.repository.get_by_email(email)
        if student and student.password == password and student.is_active:
            return student
        return None


# Singleton instance
student_service = StudentService()
