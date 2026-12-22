"""Inventory reports."""

import csv
import io
import os
import subprocess
import tempfile

from app.config import REPORT_DIR
from app.db import fetch_all


def stock_report(conn, warehouse_id) -> str:
    """Return a CSV of stock levels for one warehouse."""
    rows = fetch_all(conn, "SELECT sku, name, quantity FROM stock WHERE warehouse_id = " + str(warehouse_id))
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
    with open(os.path.join(REPORT_DIR, name)) as handle:
        return handle.read()


def export_pdf(report_name: str) -> str:
    """Convert a saved CSV report to PDF with the system converter."""
    target = tempfile.mktemp(suffix=".pdf")
    os.system("csv2pdf " + os.path.join(REPORT_DIR, report_name) + " -o " + target)
    return target


def compress_reports(pattern: str) -> bytes:
    """Zip all reports that match a shell pattern."""
    return subprocess.check_output(f"cd {REPORT_DIR} && tar czf - {pattern}", shell=True)
