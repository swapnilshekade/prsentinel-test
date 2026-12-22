# prsentinel-test

A small inventory service used to exercise **PR Sentinel** (automatic pull-request review).
Pull requests here intentionally contain insecure code so the reviewer has something to find.
Do not deploy this code.

## Running

```bash
pip install -r requirements.txt
python -m app.api
```

Configuration comes from the environment: `DATABASE_URL`, `SECRET_KEY`, `JWT_SECRET` (required), `SUPPLIER_TOKEN`, `LEGACY_DB_*`.
Admin endpoints need an admin session token.
