from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)

def test_rewrite_endpoint_returns_rewritten_prompt():
    body = {"prompt": "Add two numbers.", "strategy": "role_context"}
    response = client.post("/rewrite", json=body)
    assert response.status_code == 200
    assert "Add two numbers." in response.json()["rewritten"]

def test_rewrite_endpoint_rejects_unknown_strategy():
    body = {"prompt": "Add two numbers.", "strategy": "unknown_strategy"}
    response = client.post("/rewrite", json=body)
    assert response.status_code == 400