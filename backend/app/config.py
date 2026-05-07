"""Configuration settings loaded from environment.
"""

from pydantic import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Tutoring Platform"
    PROJECT_DESCRIPTION: str = "Backend API for a tutoring platform"
    PROJECT_VERSION: str = "0.1.0"

    DATABASE_URL: str
    JWT_SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALLOWED_ORIGINS: str = "*"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
