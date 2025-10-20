from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_analyze_basic():
    payload = {"metrics": {"revenue": 1000, "expenses": 600}}
    resp = client.post("/ai/analyze", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["revenue"] == 1000
    assert data["expenses"] == 600
    assert "profit" in data
    assert "ai_summary" in data
