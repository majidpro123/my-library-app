"""
Unit tests for the Library System API.
"""

import pytest
from app.main import app


@pytest.fixture
def client():
    """
    Pytest fixture to create a test client for the Flask app.
    """
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_check(client):
    """
    Test the root health check endpoint.
    """
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"


def test_get_books(client):
    """
    Test retrieving the list of books.
    """
    response = client.get("/api/books")
    assert response.status_code == 200
    data = response.get_json()
    assert "data" in data
    assert isinstance(data["data"], list)


def test_add_book(client):
    """
    Test adding a new book with valid data.
    """
    new_book = {"title": "Clean Code", "author": "Robert C. Martin"}
    response = client.post("/api/books", json=new_book)
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Clean Code"
    assert data["id"] is not None


def test_add_book_invalid(client):
    """
    Test adding a book with missing data (should fail).
    """
    invalid_book = {"title": "Unknown Book"}  # Missing author
    response = client.post("/api/books", json=invalid_book)
    assert response.status_code == 400
