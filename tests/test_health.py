import pytest

from app.main import app


@pytest.fixture
def client():
    return app.test_client()


def test_health_returns_ok_status(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_health_rejects_post_requests(client):
    response = client.post("/health")

    assert response.status_code == 405
