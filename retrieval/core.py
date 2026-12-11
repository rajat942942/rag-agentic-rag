"""Deterministic lexical retrieval with source-carrying extractive answers."""

import re
from dataclasses import dataclass

TOKEN = re.compile(r"[a-z0-9]+")


@dataclass(frozen=True)
class Document:
    source_id: str
    text: str


def retrieve(query: str, documents: list[Document], top_k: int = 2) -> list[Document]:
    if top_k < 1:
        raise ValueError("top_k must be positive")
    terms = set(TOKEN.findall(query.lower()))
    if not terms:
        return []
    ranked = []
    for index, document in enumerate(documents):
        words = set(TOKEN.findall(document.text.lower()))
        score = len(terms & words)
        if score:
            ranked.append((-score, index, document))
    return [row[2] for row in sorted(ranked)[:top_k]]


def answer(query: str, documents: list[Document]) -> dict[str, object]:
    matches = retrieve(query, documents)
    return {
        "answer": " ".join(document.text for document in matches)
        if matches
        else "The provided fictional knowledge base does not contain a matching passage.",
        "sources": [document.source_id for document in matches],
    }


def agentic_answer(query: str, documents: list[Document], max_queries: int = 2) -> dict[str, object]:
    if not 1 <= max_queries <= 2:
        raise ValueError("max_queries must be between 1 and 2")
    queries = [query]
    if len(TOKEN.findall(query)) < 3 and max_queries > 1:
        queries.append(f"{query} service policy")
    results: list[Document] = []
    seen: set[str] = set()
    for refined in queries[:max_queries]:
        for document in retrieve(refined, documents):
            if document.source_id not in seen:
                results.append(document)
                seen.add(document.source_id)
    return {
        "answer": " ".join(document.text for document in results)
        if results
        else "The provided fictional knowledge base does not contain a matching passage.",
        "sources": [document.source_id for document in results],
        "queries_used": min(len(queries), max_queries),
    }
