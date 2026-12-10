from unittest.mock import MagicMock, patch
from fastapi import status


def test_root_status_ok(client):
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "ok"


def test_health_check_ok(client):
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "ok", "database": "connected"}


def test_status_check_ok(client):
    for path in ("/status", "/api/v1/health", "/api/v1/status"):
        response = client.get(path)
        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {"status": "ok", "database": "connected"}


def test_health_check_db_failure(client):
    with patch("app.main.engine.connect", side_effect=Exception("DB Unreachable")):
        response = client.get("/health")
        assert response.status_code == status.HTTP_503_SERVICE_UNAVAILABLE
        assert response.json()["status"] == "unhealthy"

        status_resp = client.get("/status")
        assert status_resp.status_code == status.HTTP_503_SERVICE_UNAVAILABLE
        assert status_resp.json()["status"] == "unhealthy"
