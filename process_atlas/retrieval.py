from __future__ import annotations

import re
from collections import Counter

from process_atlas.models import ProcessDocument


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def rank_documents(query: str, docs: list[ProcessDocument], limit: int = 5) -> list[tuple[ProcessDocument, float]]:
    query_terms = tokenize(query)
    if not query_terms:
        return []

    ranked: list[tuple[ProcessDocument, float]] = []
    for doc in docs:
        bag = Counter(tokenize(f"{doc.title} {doc.content} {' '.join(doc.tags)}"))
        score = sum(bag[t] for t in query_terms)
        if score > 0:
            ranked.append((doc, float(score)))

    ranked.sort(key=lambda item: item[1], reverse=True)
    return ranked[:limit]


def build_llm_context(query: str, docs: list[ProcessDocument]) -> str:
    ranked = rank_documents(query, docs, limit=3)
    if not ranked:
        return "No relevant process documents found."

    sections = [f"Query: {query}", "Relevant documents:"]
    for doc, score in ranked:
        sections.append(
            f"- [{doc.doc_type}] {doc.title} (score={score:.1f})\n"
            f"  Tags: {', '.join(doc.tags)}\n"
            f"  Snippet: {doc.content[:220]}"
        )
    return "\n".join(sections)
