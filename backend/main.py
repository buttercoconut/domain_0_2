"""Main entry point for the backend API.

This file sets up the FastAPI application, includes routers, and configures
middleware. It is intentionally minimal so that the rest of the project can
focus on the domain logic.
"""

from fastapi import FastAPI

# Import routers from the api package
from .api import router as api_router

app = FastAPI(title="Student API")

# Include the API router under the /api prefix
app.include_router(api_router, prefix="/api")

# If you want to add more middleware or event handlers, do it here.

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
