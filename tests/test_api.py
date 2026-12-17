from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_empty_title_is_rejected():
    response = client.post("/tickets", json={"title": "", "description": "test", "requester": "Saad"})
    assert response.status_code == 422