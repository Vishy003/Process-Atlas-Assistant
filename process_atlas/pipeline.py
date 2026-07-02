from __future__ import annotations

from pydantic import BaseModel, Field

from process_atlas.models import DocType, ProcessDocument
from process_atlas.retrieval import build_llm_context
from process_atlas.store import DocumentStore


class IngestRequest(BaseModel):
    doc_id: str = Field(min_length=2, max_length=64)
    title: str = Field(min_length=3, max_length=120)
    doc_type: DocType
    content: str = Field(min_length=10, max_length=4000)
    tags: list[str] = Field(default_factory=list)


class QueryRequest(BaseModel):
    query: str = Field(min_length=2, max_length=200)


def ingest_document(store: DocumentStore, payload: IngestRequest) -> dict:
    doc = ProcessDocument(
        doc_id=payload.doc_id,
        title=payload.title,
        doc_type=payload.doc_type,
        content=payload.content,
        tags=payload.tags,
    )
    store.upsert(doc)
    return {"status": "ingested", "doc_id": doc.doc_id}


def query_knowledge(store: DocumentStore, payload: QueryRequest) -> dict:
    docs = store.all()
    context = build_llm_context(payload.query, docs)
    return {
        "query": payload.query,
        "documents_indexed": len(docs),
        "assistant_context": context,
    }
