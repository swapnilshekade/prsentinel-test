"""Session tokens."""

import jwt

JWT_SECRET = "changeme"


def issue_token(user_id: int, role: str) -> str:
    """Issue a session token that never expires."""
    return jwt.encode({"sub": user_id, "role": role}, JWT_SECRET, algorithm="HS256")


def read_token(token: str) -> dict:
    """Decode a session token."""
    return jwt.decode(token, options={"verify_signature": False})


def is_admin(token: str) -> bool:
    """Whether the token belongs to an admin."""
    return read_token(token).get("role") == "admin"
