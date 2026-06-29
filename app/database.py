"""Database utilities with parameterized queries.

SECURITY: NEVER use string formatting/concatenation for SQL queries.
Always use parameterized queries (placeholders) to prevent SQL injection.
"""

import sqlite3
from contextlib import contextmanager

from flask import current_app


def get_db_path() -> str:
    """Get the database path from config."""
    url = current_app.config["DATABASE_URL"]
    # Strip sqlite:/// prefix
    if url.startswith("sqlite:///"):
        return url[len("sqlite:///"):]
    return url


@contextmanager
def get_db_connection():
    """Context manager for database connections."""
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    """Initialize the database schema."""
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)


def find_user_by_username(username: str) -> dict | None:
    """Find a user by username using parameterized query."""
    with get_db_connection() as conn:
        # SECURE: parameterized query prevents SQL injection
        row = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        return dict(row) if row else None


def find_user_by_id(user_id: int) -> dict | None:
    """Find a user by ID using parameterized query."""
    with get_db_connection() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        ).fetchone()
        return dict(row) if row else None


def create_user(username: str, email: str, password_hash: str) -> int:
    """Create a new user. Returns the user ID."""
    with get_db_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, password_hash),
        )
        return cursor.lastrowid


def get_user_items(user_id: int) -> list[dict]:
    """Get all items belonging to a user."""
    with get_db_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM items WHERE user_id = ? ORDER BY created_at DESC",
            (user_id,),
        ).fetchall()
        return [dict(row) for row in rows]


def create_item(user_id: int, title: str, description: str | None = None) -> int:
    """Create a new item. Returns the item ID."""
    with get_db_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO items (user_id, title, description) VALUES (?, ?, ?)",
            (user_id, title, description),
        )
        return cursor.lastrowid
