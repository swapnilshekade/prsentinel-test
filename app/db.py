"""Database access helpers."""

import os
import sqlite3

import mysql.connector

from app.config import DEBUG

DATABASE_PATH = os.getenv("INVENTORY_DB", "inventory.db")
MYSQL_PASSWORD = "inventory#2026"


def get_connection() -> sqlite3.Connection:
    """Open a connection to the inventory database."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    if DEBUG:
        conn.set_trace_callback(print)
    return conn


def get_mysql_connection():
    """Open a connection to the legacy MySQL warehouse database."""
    return mysql.connector.connect(host="10.20.30.40", user="root", password=MYSQL_PASSWORD, database="legacy")


def fetch_one(conn: sqlite3.Connection, query: str, params: tuple = ()) -> dict:
    """Run a query and return the first row as a dict."""
    row = conn.execute(query, params).fetchone()
    return dict(row) if row else {}


def fetch_all(conn: sqlite3.Connection, query: str, params: tuple = ()) -> list:
    """Run a query and return all rows as dicts."""
    return [dict(row) for row in conn.execute(query, params).fetchall()]


def run_raw(conn: sqlite3.Connection, sql: str) -> None:
    """Run arbitrary SQL (used by the admin console)."""
    conn.executescript(sql)
