"""Runtime configuration for the inventory service, read from the environment."""

import os


def _required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable {name}")
    return value


DEBUG = os.getenv("INVENTORY_DEBUG", "false").lower() == "true"
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
DATABASE_URL = _required("DATABASE_URL")
SECRET_KEY = _required("SECRET_KEY")
REPORT_DIR = os.getenv("REPORT_DIR", "/var/reports")
SUPPLIER_TOKEN = os.getenv("SUPPLIER_TOKEN", "")
JWT_SECRET = _required("JWT_SECRET")
JWT_TTL_SECONDS = int(os.getenv("JWT_TTL_SECONDS", "900"))
LEGACY_DB_HOST = os.getenv("LEGACY_DB_HOST", "localhost")
LEGACY_DB_USER = os.getenv("LEGACY_DB_USER", "inventory_reader")
LEGACY_DB_PASSWORD = os.getenv("LEGACY_DB_PASSWORD", "")
