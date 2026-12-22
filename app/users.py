"""User accounts."""

import hashlib
import hmac
import os

from app.db import fetch_one

PBKDF2_ITERATIONS = 310_000


def hash_password(password: str, salt: bytes) -> str:
    """Hash a password with PBKDF2-SHA256."""
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, PBKDF2_ITERATIONS).hex()


def create_user(conn, username: str, password: str) -> int:
    """Create a user and return its id."""
    salt = os.urandom(16)
    cur = conn.execute(
        "INSERT INTO users (username, password_hash, salt) VALUES (?, ?, ?)",
        (username, hash_password(password, salt), salt.hex()),
    )
    conn.commit()
    return cur.lastrowid


def get_user(conn, user_id: int) -> dict:
    """Load one user by id."""
    return fetch_one(conn, "SELECT id, username FROM users WHERE id = ?", (user_id,))


def verify_password(conn, username: str, password: str) -> bool:
    """Check a user's password in constant time."""
    row = fetch_one(conn, "SELECT password_hash, salt FROM users WHERE username = ?", (username,))
    if not row:
        return False
    expected = hash_password(password, bytes.fromhex(row["salt"]))
    return hmac.compare_digest(expected, row["password_hash"])
