from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

from app.main import app
import app.main as main


client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_database_readiness(monkeypatch):
    test_engine = create_engine("sqlite:///:memory:")

    monkeypatch.setattr(main, "engine", test_engine)

    try:
        response = client.get("/ready")

        assert response.status_code == 200
        assert response.json()["database"] == "connected"

    finally:
        test_engine.dispose()


def test_database_unavailable(monkeypatch):
    class UnavailableEngine:
        def connect(self):
            raise SQLAlchemyError("Connection failed")

    monkeypatch.setattr(main, "engine", UnavailableEngine())

    response = client.get("/ready")

    assert response.status_code == 503