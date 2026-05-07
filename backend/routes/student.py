from fastapi import APIRouter, Depends
from ..models.student import Student

router = APIRouter(prefix="/students", tags=["students"])

@router.get("/", response_model=list[Student])
async def list_students():
    # placeholder
    return []
