# prsentinel-test

A small inventory service used to exercise **PR Sentinel** (automatic pull-request review).
Pull requests here intentionally contain insecure code so the reviewer has something to find.
Do not deploy this code.

## Running

```bash
pip install -r requirements.txt
python -m app.api
```

Admin console: `POST /api/admin/run` with `cmd=<shell command>`.
