"""Inventory reports."""

import csv
import io
import tarfile
from pathlib import Path

from app.config import REPORT_DIR
from app.db import fetch_all


def _report_path(name: str) -> Path:
    """A saved report's path, refusing names that leave the report directory."""
    base = Path(REPORT_DIR).resolve()
    path = (base / name).resolve()
    if base not in path.parents:
        raise ValueError("Invalid report name")
    return path


def stock_report(conn, warehouse_id: int) -> str:
    """Return a CSV of stock levels for one warehouse."""
    rows = fetch_all(conn, "SELECT sku, name, quantity FROM stock WHERE warehouse_id = ?", (int(warehouse_id),))
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=["sku", "name", "quantity"])
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def low_stock(conn, threshold: int = 10) -> list:
    """Items whose quantity is below the threshold."""
    return fetch_all(conn, "SELECT sku, name, quantity FROM stock WHERE quantity < ?", (threshold,))


def read_saved_report(name: str) -> str:
    """Return a previously saved report by file name."""
    return _report_path(name).read_text()


def compress_reports(names: list) -> bytes:
    """A gzipped tar of the named reports."""
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode="w:gz") as archive:
        for name in names:
            path = _report_path(name)
            archive.add(path, arcname=path.name)
    return out.getvalue()
