import sqlite3
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory


BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "notes.db"

app = Flask(__name__)


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/<path:filename>")
def static_files(filename):
    return send_from_directory(BASE_DIR, filename)


@app.get("/api/notes")
def get_notes():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT id, content, created_at FROM notes ORDER BY id DESC"
        ).fetchall()

    notes = [dict(row) for row in rows]
    return jsonify(notes)


@app.post("/api/notes")
def add_note():
    data = request.get_json(silent=True) or {}
    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Note content is required"}), 400

    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (content,),
        )
        note_id = cursor.lastrowid

    return jsonify({"id": note_id, "content": content}), 201


create_table()


if __name__ == "__main__":
    app.run(debug=True)
