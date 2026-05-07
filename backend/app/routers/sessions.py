"""Session router – schedule and list sessions.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .. import schemas, models
from ..database import get_db
from ..dependencies import get_current_user

router = APIRouter()

# Schedule session
@router.post("/", response_model=schemas.SessionOut)
async def schedule_session(session_in: schemas.SessionCreate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    if not current_user.is_tutor:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only tutors can schedule sessions")
    stmt = select(models.Tutor).where(models.Tutor.id == session_in.tutor_id)
    result = await db.execute(stmt)
    tutor = result.scalar_one_or_none()
    if not tutor or tutor.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid tutor ID")
    session_obj = models.Session(tutor_id=session_in.tutor_id, student_id=current_user.id, scheduled_at=session_in.scheduled_at, duration_minutes=session_in.duration_minutes)
    db.add(session_obj)
    await db.commit()
    await db.refresh(session_obj)
    return session_obj

# List sessions for current user
@router.get("/", response_model=list[schemas.SessionOut])
async def list_sessions(db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    stmt = select(models.Session).where(models.Session.student_id == current_user.id)
    result = await db.execute(stmt)
    sessions = result.scalars().all()
    return sessions
