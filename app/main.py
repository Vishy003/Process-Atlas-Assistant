from __future__ import annotations

import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from process_atlas.pipeline import IngestRequest, QueryRequest, ingest_document, query_knowledge
from process_atlas.store import DocumentStore

app = FastAPI(title="Process Atlas Assistant")
app.state.store = DocumentStore(os.getenv("PROCESS_ATLAS_STORE", "data/process_documents.json"))
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "process-atlas-assistant"}


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    with open(os.path.join(STATIC_DIR, "index.html"), encoding="utf-8") as page:
        return HTMLResponse(page.read())


@app.post("/documents/ingest")
def documents_ingest(payload: IngestRequest) -> dict:
    return ingest_document(app.state.store, payload)


@app.post("/assistant/context")
def assistant_context(payload: QueryRequest) -> dict:
    return query_knowledge(app.state.store, payload)
