import pytest
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch
from src.main import app

client = TestClient(app)

@patch('src.agent.core.agent.run', new_callable=AsyncMock)
def test_chat_api_success(mock_run):
    mock_run.return_value.data = "This is a mock response"

    response = client.post("/chat", json={"message": "hello"})
    
    assert response.status_code == 200
    # Expected camelCase response
    assert response.json() == {"reply": "This is a mock response"}

    mock_run.assert_called_once_with("hello")

@patch('src.agent.core.agent.run', new_callable=AsyncMock)
def test_chat_api_llm_error(mock_run):
    mock_run.side_effect = Exception("Simulated LLM error")

    response = client.post("/chat", json={"message": "hello"})
    
    assert response.status_code == 500
    assert response.json() == {
        "detail": {
            "code": "LLM_ERROR",
            "message": "Simulated LLM error"
        }
    }
