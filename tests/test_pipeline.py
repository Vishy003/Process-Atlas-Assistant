from process_atlas.pipeline import IngestRequest, QueryRequest, ingest_document, query_knowledge
from process_atlas.store import DocumentStore


def test_ingest_and_query(tmp_path) -> None:
    store = DocumentStore(str(tmp_path / "docs.json"))

    ingest_document(
        store,
        IngestRequest(
            doc_id="inc-checkout-204",
            title="Checkout Latency Incident Review",
            doc_type="experiment",
            content="Checkout p95 latency improved after Redis cache warmup and a database index fix.",
            tags=["checkout", "latency", "redis", "database-index"],
        ),
    )

    result = query_knowledge(store, QueryRequest(query="checkout latency redis index"))
    assert result["documents_indexed"] == 1
    assert "Checkout Latency Incident Review" in result["assistant_context"]
