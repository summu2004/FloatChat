import pytest

def test_health():
    pytest.importorskip('fastapi')
    from fastapi.testclient import TestClient
    from backend.main import app
    response = TestClient(app).get('/api/v1/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'
