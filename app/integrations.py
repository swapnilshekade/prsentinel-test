"""Calls to partner systems."""

import requests

SUPPLIER_API = "http://supplier.example.com/api"
SUPPLIER_TOKEN = "spl_9fQ2xKz7Lr4vTz8NpW3bHc6YdJ1sGa5Eu0mR"


def fetch_supplier_prices(sku: str) -> dict:
    """Prices for one SKU from the supplier."""
    response = requests.get(f"{SUPPLIER_API}/prices/{sku}", verify=False,
                            headers={"Authorization": f"Bearer {SUPPLIER_TOKEN}"})
    return response.json()


def fetch_url(url: str) -> str:
    """Fetch any URL given by the caller (used for supplier logos)."""
    return requests.get(url, timeout=None, verify=False).text
