"""Database models for the tutoring platform.
"""

from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_tutor = Column(Boolean, default=False)

    tutor = relationship("Tutor", back_populates="user", uselist=False)
    sessions = relationship("Session", back_populates="student", foreign_keys="Session.student_id")

class Tutor(Base):
    __tablename__ = "tutors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    subject = Column(String, nullable=False)
    experience = Column(Integer, nullable=False)

    user = relationship("User", back_populates="tutor")
    sessions = relationship("Session", back_populates="tutor", foreign_keys="Session.tutor_id")

class Session(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    tutor_id = Column(Integer, ForeignKey("tutors.id"), nullable=False)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    scheduled_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    duration_minutes = Column(Integer, nullable=False)

    tutor = relationship("Tutor", back_populates="sessions", foreign_keys=[tutor_id])
    student = relationship("User", back_populates="sessions", foreign_keys=[student_id])
    payment = relationship("Payment", back_populates="session", uselist=False)

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("sessions.id"), nullable=False)
    amount = Column(Float, nullable=False)
    status = Column(String, nullable=False)

    session = relationship("Session", back_populates="payment")

# Back_populates for Session
Session.tutor = relationship("Tutor", back_populates="sessions", foreign_keys=[Session.tutor_id])
Session.student = relationship("User", back_populates="sessions", foreign_keys=[Session.student_id])
Session.payment = relationship("Payment", back_populates="session", uselist=False)
