"""API router for student-related endpoints.

The router is mounted at /api in the main application. It exposes CRUD
operations for the Student model.
"""

from fastapi import APIRouter, HTTPException, status
from typing import List

from ..models.student import Student

router = APIRouter()

# In-memory storage for demonstration purposes
students_db: List[Student] = []

@router.get("/students", response_model=List[Student])
async def get_students() -> List[Student]:
    """Return a list of all students."""
    return students_db

@router.post("/students", response_model=Student, status_code=status.HTTP_201_CREATED)
async def create_student(student: Student) -> Student:
    """Create a new student and return it."""
    students_db.append(student)
    return student

@router.get("/students/{student_id}", response_model=Student)
async def get_student(student_id: int) -> Student:
    """Retrieve a student by ID."""
    for s in students_db:
        if s.id == student_id:
            return s
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

@router.put("/students/{student_id}", response_model=Student)
async def update_student(student_id: int, updated: Student) -> Student:
    """Update an existing student."""
    for idx, s in enumerate(students_db):
        if s.id == student_id:
            students_db[idx] = updated
            return updated
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

@router.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(student_id: int) -> None:
    """Delete a student by ID."""
    for idx, s in enumerate(students_db):
        if s.id == student_id:
            del students_db[idx]
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
