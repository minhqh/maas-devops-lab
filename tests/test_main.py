from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome to MaaS API" in response.json()["message"]

def test_fibonacci_success():
    response = client.get("/fibonacci/10")
    assert response.status_code == 200
    assert response.json()["result"] == 55
    assert "processed_by" in response.json()

def test_fibonacci_too_large():
    response = client.get("/fibonacci/50")
    assert response.status_code == 400
    assert "too large" in response.json()["detail"]