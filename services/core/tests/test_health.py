import os

import pytest
from fastapi.testclient import TestClient

from mizan.api.main import app


@pytest.mark.db
@pytest.mark.skipif("DATABASE_URL" not in os.environ, reason="needs a running Postgres")
def test_health_reports_database_and_pgvector() -> None:
    # Runs in CI (Postgres service) and inside docker-compose; skipped on a bare laptop.
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok", "pgvector": True}


def test_health_degrades_when_database_is_unreachable(monkeypatch: pytest.MonkeyPatch) -> None:
    from mizan.db import session as db_session
    from mizan.settings import get_settings

    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://x:x@127.0.0.1:1/none")
    get_settings.cache_clear()
    db_session.get_engine.cache_clear()
    try:
        body = TestClient(app).get("/health").json()
    finally:
        get_settings.cache_clear()
        db_session.get_engine.cache_clear()
    assert body == {"status": "degraded", "database": "unreachable", "pgvector": False}
