"""Tests for health and empty-state cases endpoints."""

from fastapi.testclient import TestClient


def test_health(client: TestClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["service"] == "clearloop-api"
    assert payload["database"]["connected"] is True
    assert payload["database"]["dialect"] == "sqlite"
    assert payload["database"]["migration_revision"] == "0001_initial_schema"


def test_cases_empty(client: TestClient) -> None:
    cases_response = client.get("/api/v1/cases")
    assert cases_response.status_code == 200
    assert cases_response.json() == []

    summary_response = client.get("/api/v1/cases/summary")
    assert summary_response.status_code == 200
    assert summary_response.json() == {
        "pending_review": 0,
        "active": 0,
        "overdue": 0,
        "completed": 0,
    }
