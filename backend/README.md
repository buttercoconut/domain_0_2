# README for the tutoring platform backend

## Overview

This repository contains the backend API for a tutoring platform. It is built with FastAPI, SQLAlchemy (async), and PostgreSQL. The API supports user registration, authentication, tutor profiles, session scheduling, and payment processing.

## Tech Stack

- **FastAPI** – Web framework
- **SQLAlchemy** – ORM (async)
- **PostgreSQL** – Database
- **JWT** – Authentication
- **Docker** – Containerization
- **Docker Compose** – Local development stack
- **Alembic** – Database migrations

## Getting Started

```bash
# Clone the repo
git clone <repo-url>
cd <repo>/backend

# Create a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations (you need to set up a DB first)
# alembic upgrade head

# Run the server
uvicorn app.main:app --reload
```

### Docker

```bash
docker compose up --build
```

The API will be available at `http://localhost:8000`.

## API Endpoints

- `POST /users/register` – Register a new user
- `POST /users/token` – Login and receive a JWT
- `GET /users/me` – Get current user profile
- `POST /tutors/` – Create tutor profile (requires tutor role)
- `GET /tutors/me` – Get current tutor profile
- `POST /sessions/` – Schedule a new session
- `GET /sessions/my` – List sessions for current user
- `POST /payments/` – Create a payment record

## Testing

```bash
pytest tests/
```

## License

MIT License
