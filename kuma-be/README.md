# Kuma Backend

FastAPI scaffold for Kuma AI. The first version keeps data in memory so the
frontend and API contract can move before PostgreSQL, S3, Redis, and workers are
wired in.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs are available at `http://127.0.0.1:8000/docs`.
