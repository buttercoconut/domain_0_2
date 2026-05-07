"""Tutor router – create and get tutor profile.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .. import schemas, models
from ..database import get_db
from ..dependencies import get_current_user

router = APIRouter()

# Create tutor profile
@router.post("/", response_model=schemas.TutorOut)
async def create_tutor(tutor_in: schemas.TutorCreate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    if current_user.is_tutor:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already a tutor")
    tutor = models.Tutor(user_id=current_user.id, subject=tutor_in.subject, experience=tutor_in.experience)
    current_user.is_tutor = True
    db.add(tutor)
    await db.commit()
    await db.refresh(tutor)
    return tutor

# Get tutor profile
@router.get("/me", response_model=schemas.TutorOut)
async def get_tutor_profile(current_user: models.User = Depends(get_current_user)):
    if not current_user.is_tutor or not current_user.tutor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tutor profile not found")
    return current_user.tutor
