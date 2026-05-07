"""Payments router – create payment record.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .. import schemas, models
from ..database import get_db
from ..dependencies import get_current_user

router = APIRouter()

@router.post("/", response_model=schemas.PaymentOut)
async def create_payment(payment_in: schemas.PaymentCreate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    stmt = select(models.Session).where(models.Session.id == payment_in.session_id, models.Session.student_id == current_user.id)
    result = await db.execute(stmt)
    session_obj = result.scalar_one_or_none()
    if not session_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found or not owned by user")
    payment = models.Payment(session_id=payment_in.session_id, amount=payment_in.amount, status="pending")
    db.add(payment)
    await db.commit()
    await db.refresh(payment)
    return payment
