from fastapi.testclient import TestClient
from paperwork_assistant.api import app, get_llm

class FakeLLM:
    def ask(self, question:str) -> str:
        return "Check pass"
import pytest

@pytest.fixture(autouse=True)
def clear_overrides():
    yield
    app.dependency_overrides.clear()
    
def test_ask_fake_answer():
    app.dependency_overrides[get_llm] = lambda: FakeLLM()
    client = TestClient(app)
    response = client.post("/ask", json={"question": "Hello?"})
    assert response.status_code == 200
    assert response.json() == {"answer": "Check pass", "sources": []}

def test_health():
    app.dependency_overrides[get_llm] = lambda: FakeLLM()
    client = TestClient(app)
    response = client.get("/health")
    assert response.json() == {"status": "ok"}

def test_ask_missing_question():
    app.dependency_overrides[get_llm] = lambda: FakeLLM()
    client = TestClient(app)
    response = client.post("/ask", json={})
    assert response.status_code == 422