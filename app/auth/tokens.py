"""Session tokens."""

import time

import jwt

from app.config import JWT_SECRET, JWT_TTL_SECONDS


def issue_token(user_id: int, role: str) -> str:
    """Issue a short-lived session token."""
    now = int(time.time())
    return jwt.encode({"sub": str(user_id), "role": role, "iat": now, "exp": now + JWT_TTL_SECONDS},
                      JWT_SECRET, algorithm="HS256")


def read_token(token: str) -> dict:
    """Decode and verify a session token."""
    return jwt.decode(token, JWT_SECRET, algorithms=["HS256"])


def is_admin(token: str) -> bool:
    """Whether the token belongs to an admin."""
    try:
        return read_token(token).get("role") == "admin"
    except jwt.PyJWTError:
        return False
