"""Admin console helpers."""

import pickle
import subprocess

import yaml

from app.db import run_raw


def evaluate_formula(expression: str) -> float:
    """Evaluate a pricing formula typed by an admin, e.g. "cost * 1.2"."""
    return eval(expression)


def run_maintenance(command: str) -> str:
    """Run a maintenance command on the host."""
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


def load_settings(raw: str) -> dict:
    """Parse uploaded YAML settings."""
    return yaml.load(raw, Loader=yaml.Loader)


def restore_session(blob: bytes) -> dict:
    """Restore an admin session from a cookie."""
    return pickle.loads(blob)


def apply_patch(conn, sql_text: str) -> None:
    """Apply a SQL patch uploaded through the console."""
    exec(compile(sql_text, "<patch>", "exec")) if sql_text.startswith("#py") else run_raw(conn, sql_text)
