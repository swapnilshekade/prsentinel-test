"""Database access helpers."""

import logging
import os
import sqlite3

import pymysql

from app.config import DEBUG, LEGACY_DB_HOST, LEGACY_DB_PASSWORD, LEGACY_DB_USER

DATABASE_PATH = os.getenv("INVENTORY_DB", "inventory.db")
logger = logging.getLogger(__name__)


def get_connection() -> sqlite3.Connection:
    """Open a connection to the inventory database."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    if DEBUG:
        conn.set_trace_callback(logger.debug)
    return conn


def get_legacy_connection():
    """Open a read-only connection to the legacy warehouse database."""
    return pymysql.connect(host=LEGACY_DB_HOST, user=LEGACY_DB_USER, password=LEGACY_DB_PASSWORD, database="legacy")


def fetch_one(conn: sqlite3.Connection, query: str, params: tuple) -> dict:
    """Run a parameterised query and return the first row as a dict."""
    row = conn.execute(query, params).fetchone()
    return dict(row) if row else {}


def fetch_all(conn: sqlite3.Connection, query: str, params: tuple) -> list:
    """Run a parameterised query and return all rows as dicts."""
    return [dict(row) for row in conn.execute(query, params).fetchall()]
