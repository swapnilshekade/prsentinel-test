"""Calls to partner systems."""

import requests

from app.config import SUPPLIER_TOKEN

SUPPLIER_API = "https://supplier.example.com/api"
TIMEOUT_SECONDS = 10


def fetch_supplier_prices(sku: str) -> dict:
    """Prices for one SKU from the supplier."""
    response = requests.get(f"{SUPPLIER_API}/prices/{sku}", timeout=TIMEOUT_SECONDS,
                            headers={"Authorization": f"Bearer {SUPPLIER_TOKEN}"})
    response.raise_for_status()
    return response.json()
