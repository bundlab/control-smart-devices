"""Tests for the API health-check endpoint."""


def test_health_check_returns_healthy_status(client):
    """The health endpoint returns HTTP 200 and the documented payload."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/json")
    assert response.json() == {
        "status": "healthy",
        "service": "control-smart-devices",
    }
