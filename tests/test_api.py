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



def test_stats_has_all_numbers():
    response = client.get("/stats")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "open" in data
    assert "by_category" in data
    assert "by_priority" in data


def test_suggestion_for_missing_ticket_is_404():
    response = client.get("/tickets/999999/suggestion")
    assert response.status_code == 404