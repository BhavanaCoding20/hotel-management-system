"""
auth.py
-------
Handles admin login for the Admin Panel.

Passwords are never stored in plain text - they are hashed with
SHA-256 before saving, and the login check compares hashes, not raw
passwords. This is a simple approach good enough for a student
project; a production system would use a stronger algorithm like
bcrypt, but the core idea (never store plain-text passwords) is
the same.
"""

import hashlib
from db import get_connection


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def create_admin(username: str, password: str) -> bool:
    """Creates a new admin account. Returns False if username already exists."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        password_hash = hash_password(password)
        cursor.execute(
            "INSERT INTO admins (username, password_hash) VALUES (%s, %s)",
            (username, password_hash),
        )
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        cursor.close()
        conn.close()


def login(username: str, password: str) -> bool:
    """Returns True if username + password match a stored admin account."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT password_hash FROM admins WHERE username = %s", (username,)
    )
    row = cursor.fetchone()
    cursor.close()
    conn.close()

    if row is None:
        return False

    stored_hash = row[0]
    return stored_hash == hash_password(password)


def admin_exists() -> bool:
    """Checks if at least one admin account has been created."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM admins")
    count = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return count > 0
