"""Pydantic schemas for request/response models.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr

# User schemas
class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: str
    is_tutor: bool

    class Config:
        orm_mode = True

# Tutor schemas
class TutorCreate(BaseModel):
    subject: str
    experience: int

class TutorOut(BaseModel):
    id: int
    subject: str
    experience: int

    class Config:
        orm_mode = True

# Session schemas
class SessionCreate(BaseModel):
    tutor_id: int
    scheduled_at: datetime
    duration_minutes: int

class SessionOut(BaseModel):
    id: int
    tutor_id: int
    student_id: int
    scheduled_at: datetime
    duration_minutes: int

    class Config:
        orm_mode = True

# Payment schemas
class PaymentCreate(BaseModel):
    session_id: int
    amount: float

class PaymentOut(BaseModel):
    id: int
    session_id: int
    amount: float
    status: str

    class Config:
        orm_mode = True
