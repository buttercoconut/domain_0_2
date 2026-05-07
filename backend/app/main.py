"""FastAPI application entry point.
"""

from fastapi import FastAPI
from .routers import users, tutors, sessions, payments

app = FastAPI(
    title="Tutoring Platform API",
    description="Backend API for a tutoring platform",
    version="0.1.0",
)

app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(tutors.router, prefix="/tutors", tags=["tutors"])
app.include_router(sessions.router, prefix="/sessions", tags=["sessions"])
app.include_router(payments.router, prefix="/payments", tags=["payments"])

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to the Tutoring Platform API"}
