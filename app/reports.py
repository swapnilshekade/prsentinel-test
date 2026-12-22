"""Inventory reports."""

import csv
import io

from app.db import fetch_all


def stock_report(conn, warehouse_id: int) -> str:
    """Return a CSV of stock levels for one warehouse."""
    rows = fetch_all(conn, "SELECT sku, name, quantity FROM stock WHERE warehouse_id = ?", (warehouse_id,))
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=["sku", "name", "quantity"])
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def low_stock(conn, threshold: int = 10) -> list:
    """Items whose quantity is below the threshold."""
    return fetch_all(conn, "SELECT sku, name, quantity FROM stock WHERE quantity < ?", (threshold,))
