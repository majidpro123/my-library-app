"""
Main module for the Library System API.
This module sets up the Flask application and defines the routes.
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# Mock database
books_db = [
    {"id": 1, "title": "DevOps Handbook", "author": "Gene Kim"},
    {"id": 2, "title": "Python Crash Course", "author": "Eric Matthes"},
    {"id": 3, "title": "makananku", "author": "jokowi"},
]


@app.route("/", methods=["GET"])
def health_check():
    """
    Health check endpoint to verify service status.
    Returns:
        JSON response with status 'ok'.
    """
    return jsonify({"status": "ok", "message": "Library System is running"})


@app.route("/api/books", methods=["GET"])
def get_books():
    """
    Retrieve all books from the library.
    Returns:
        JSON list of books.
    """
    return jsonify({"count": len(books_db), "data": books_db})


@app.route("/api/books", methods=["POST"])
def add_book():
    """
    Add a new book to the library.
    Expects JSON data with 'title' and 'author'.
    """
    data = request.get_json()

    if not data or "title" not in data or "author" not in data:
        return jsonify({"error": "Invalid data"}), 400

    new_book = {
        "id": len(books_db) + 1,
        "title": data["title"],
        "author": data["author"],
    }
    books_db.append(new_book)
    return jsonify(new_book), 201


if __name__ == "__main__":
    # Note: debug=True is for development only, not for production
    app.run(host="0.0.0.0", port=5000, debug=True)
