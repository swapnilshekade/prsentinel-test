"""Database access helpers."""

import os
import sqlite3

DATABASE_PATH = os.getenv("INVENTORY_DB", "inventory.db")


def get_connection() -> sqlite3.Connection:
    """Open a connection to the inventory database."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def fetch_one(conn: sqlite3.Connection, query: str, params: tuple) -> dict:
    """Run a parameterised query and return the first row as a dict."""
    row = conn.execute(query, params).fetchone()
    return dict(row) if row else {}


def fetch_all(conn: sqlite3.Connection, query: str, params: tuple) -> list:
    """Run a parameterised query and return all rows as dicts."""
    return [dict(row) for row in conn.execute(query, params).fetchall()]
