"""Unit tests for the backend API.

These tests use FastAPI's TestClient to exercise the CRUD endpoints.
"""

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_create_and_get_student():
    # Create a student
    response = client.post("/api/students", json={"id": 1, "name": "Alice", "age": 15, "grade": "10"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice"

    # Retrieve the student
    response = client.get("/api/students/1")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Alice"


def test_update_student():
    # Update the student
    response = client.put("/api/students/1", json={"id": 1, "name": "Alice Updated", "age": 16, "grade": "11"})
    assert response.status_code == 200
    data = response.json()
    assert data["age"] == 16


def test_delete_student():
    # Delete the student
    response = client.delete("/api/students/1")
    assert response.status_code == 204

    # Verify deletion
    response = client.get("/api/students/1")
    assert response.status_code == 404
