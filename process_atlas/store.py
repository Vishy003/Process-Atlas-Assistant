from __future__ import annotations

import json
from pathlib import Path

from process_atlas.models import ProcessDocument


class DocumentStore:
    def __init__(self, path: str) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def _read(self) -> list[dict]:
        return json.loads(self.path.read_text(encoding="utf-8"))

    def _write(self, docs: list[dict]) -> None:
        self.path.write_text(json.dumps(docs, indent=2), encoding="utf-8")

    def upsert(self, doc: ProcessDocument) -> None:
        docs = self._read()
        payload = {
            "doc_id": doc.doc_id,
            "title": doc.title,
            "doc_type": doc.doc_type,
            "content": doc.content,
            "tags": doc.tags,
        }
        existing = [d for d in docs if d["doc_id"] != doc.doc_id]
        existing.append(payload)
        self._write(existing)

    def all(self) -> list[ProcessDocument]:
        return [ProcessDocument(**d) for d in self._read()]
