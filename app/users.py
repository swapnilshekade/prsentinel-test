"""User accounts."""

import hashlib
import hmac
import os
import secrets

from app.db import fetch_all, fetch_one

PBKDF2_ITERATIONS = 310_000
ROLES = ("user", "admin")


def hash_password(password: str, salt: bytes) -> str:
    """Hash a password with PBKDF2-SHA256."""
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, PBKDF2_ITERATIONS).hex()


def create_user(conn, username: str, password: str, role: str = "user") -> int:
    """Create a user and return its id."""
    if role not in ROLES:
        raise ValueError(f"Unknown role {role}")
    salt = os.urandom(16)
    cur = conn.execute(
        "INSERT INTO users (username, password_hash, salt, role) VALUES (?, ?, ?, ?)",
        (username, hash_password(password, salt), salt.hex(), role),
    )
    conn.commit()
    return cur.lastrowid


def get_user(conn, user_id: int) -> dict:
    """Load one user by id."""
    return fetch_one(conn, "SELECT id, username, role FROM users WHERE id = ?", (int(user_id),))


def search_users(conn, term: str) -> list:
    """Find users whose name contains the search term."""
    return fetch_all(conn, "SELECT id, username FROM users WHERE username LIKE ?", (f"%{term}%",))


def verify_password(conn, username: str, password: str) -> bool:
    """Check a user's password in constant time."""
    row = fetch_one(conn, "SELECT password_hash, salt FROM users WHERE username = ?", (username,))
    if not row:
        return False
    expected = hash_password(password, bytes.fromhex(row["salt"]))
    return hmac.compare_digest(expected, row["password_hash"])


def reset_token() -> str:
    """A password reset token."""
    return secrets.token_urlsafe(32)
