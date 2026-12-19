
from fastapi.testclient import TestClient
import api
client = TestClient(api.app)
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
def test_chat_success(monkeypatch):
    def fake_generate_response(messages):
        return "Hello! I am your AI assistant."
    monkeypatch.setattr(api, "generate_response", fake_generate_response)
    response = client.post(
        "/chat",
        json={
            "session_id": "test_session",
            "message": "Hello"
        }
    )
    assert response.status_code == 200
    assert response.json()["ai_response"] == "Hello! I am your AI assistant."
def test_chat_context(monkeypatch):
    def fake_generate_response(messages):
        return "I remember our conversation."
    monkeypatch.setattr(api, "generate_response", fake_generate_response)
    response = client.post(
        "/chat",
        json={
            "session_id": "context_session",
            "message": "Remember this conversation"
        }
    )
    assert response.status_code == 200
    assert response.json()["session_id"] == "context_session"
def test_empty_message():
    response = client.post(
        "/chat",
        json={
            "session_id": "test_session",
            "message": ""
        }
    )
    assert response.status_code == 422
def test_reset_session():
    client.post(
        "/chat",
        json={
            "session_id": "reset_session",
            "message": "Hello"
        }
    )
    response = client.delete("/reset/reset_session")
    assert response.status_code == 200
    assert response.json()["message"] == "Conversation reset successfully"
def test_reset_unknown_session():
    response = client.delete("/reset/unknown_session")
    assert response.status_code == 404
