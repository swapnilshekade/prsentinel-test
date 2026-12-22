import os

for name in ("DATABASE_URL", "SECRET_KEY", "JWT_SECRET"):
    os.environ.setdefault(name, f"test-{name.lower()}")
