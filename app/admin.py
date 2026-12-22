"""Admin console helpers."""

import ast
import json
import operator

import yaml

ALLOWED_OPERATORS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
MAINTENANCE_TASKS = ("vacuum", "reindex")


def evaluate_formula(expression: str, cost: float) -> float:
    """Evaluate a pricing formula such as "cost * 1.2" (numbers, cost and + - * / only)."""

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.Name) and node.id == "cost":
            return cost
        if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_OPERATORS:
            return ALLOWED_OPERATORS[type(node.op)](walk(node.left), walk(node.right))
        raise ValueError("Unsupported formula")

    return walk(ast.parse(expression, mode="eval"))


def run_maintenance(conn, task: str) -> None:
    """Run one of the allowed database maintenance tasks."""
    if task not in MAINTENANCE_TASKS:
        raise ValueError(f"Unknown task {task}")
    conn.execute("VACUUM" if task == "vacuum" else "REINDEX")


def load_settings(raw: str) -> dict:
    """Parse uploaded YAML settings."""
    return yaml.safe_load(raw) or {}


def restore_session(blob: bytes) -> dict:
    """Restore an admin session from its JSON form."""
    return json.loads(blob)
