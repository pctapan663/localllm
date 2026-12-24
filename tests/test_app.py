import pytest

from localllm import app as app_module
from localllm.app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as client:
        yield client


def test_landing_page(client) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert b"LocalLLM" in response.data
    assert b'name="query"' in response.data
    assert b">Submit</button>" in response.data
    assert b'id="answer"' in response.data


def test_ask_returns_ollama_answer(client, monkeypatch) -> None:
    monkeypatch.setattr(app_module, "ask", lambda query: f"echo: {query}")

    response = client.post("/ask", json={"query": "hello"})

    assert response.status_code == 200
    assert response.get_json() == {"answer": "echo: hello"}


def test_ask_rejects_empty_query(client) -> None:
    response = client.post("/ask", json={"query": "   "})

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_ask_reports_unreachable_ollama(client, monkeypatch) -> None:
    def fail(query):
        raise ConnectionError

    monkeypatch.setattr(app_module, "ask", fail)

    response = client.post("/ask", json={"query": "hello"})

    assert response.status_code == 503
    assert "Ollama" in response.get_json()["error"]
