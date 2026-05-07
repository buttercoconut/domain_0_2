"""Pydantic model for a student.

The model includes basic fields that are sufficient for the example API.
"""

from pydantic import BaseModel

class Student(BaseModel):
    id: int
    name: str
    age: int
    grade: str
