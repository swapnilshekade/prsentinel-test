import sqlite3

from app.users import create_user, get_user, verify_password


def _conn():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password_hash TEXT, salt TEXT)")
    return conn


def test_create_and_verify():
    conn = _conn()
    user_id = create_user(conn, "alice", "correct horse")
    assert get_user(conn, user_id)["username"] == "alice"
    assert verify_password(conn, "alice", "correct horse")
    assert not verify_password(conn, "alice", "wrong")
