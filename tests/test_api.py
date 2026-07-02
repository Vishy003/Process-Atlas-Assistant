from fastapi.testclient import TestClient

from app.main import app
from process_atlas.store import DocumentStore

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_index_page() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "Process Atlas Assistant" in response.text
    assert "Checkout API Latency Incident" in response.text
    assert "Generate Handoff Context" in response.text


def test_ingest_and_context_flow(tmp_path) -> None:
    app.state.store = DocumentStore(str(tmp_path / "api_docs.json"))
    ingest = client.post(
        "/documents/ingest",
        json={
            "doc_id": "sop-deploy-12",
            "title": "Production Rollback SOP",
            "doc_type": "sop",
            "content": "Rollback if two health checks fail after canary promotion.",
            "tags": ["deployment", "rollback", "canary"],
        },
    )
    assert ingest.status_code == 200

    context = client.post("/assistant/context", json={"query": "rollback canary health checks"})
    assert context.status_code == 200
    assert "Production Rollback SOP" in context.json()["assistant_context"]
