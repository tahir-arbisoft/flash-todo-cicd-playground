"""
Smoke test for flask-todo. Runs without a real Postgres by stubbing DATABASE_URL.

The app raises if DATABASE_URL is not set at import time, so we set a dummy
value before importing. We do not actually call any DB-touching endpoint here;
the routes that touch the DB will be tested with an integration suite later.
"""

import os
import sys
import pathlib

# Make sample-app/app.py importable as `app` regardless of pytest's cwd.
SAMPLE_APP = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SAMPLE_APP))

# Set the env var the app requires before importing.
os.environ.setdefault(
    "DATABASE_URL",
    "postgresql://stub:stub@localhost:5432/stub",
)


def test_healthz_returns_200() -> None:
    """The liveness probe does not touch the DB; it must answer 200."""
    import app as flask_todo

    client = flask_todo.app.test_client()
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}
