import pytest
from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_health_check_returns_200():
    """GET /health 應回傳 HTTP 200 OK。"""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_check_returns_json_status_ok():
    """GET /health 應回傳 JSON 結構 {\"status\": \"ok\"}。"""
    response = client.get("/health")
    assert response.json() == {"status": "ok"}


def test_health_check_content_type_is_json():
    """GET /health 應回傳 Content-Type: application/json。"""
    response = client.get("/health")
    assert "application/json" in response.headers["content-type"]
