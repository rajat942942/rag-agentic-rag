import pytest

from retrieval.core import Document, agentic_answer, answer, retrieve

DOCS = [
    Document("policy-a", "Fictional support hours are 9 to 5."),
    Document("policy-b", "Fictional account holders can request reset links."),
]


def test_rag_answer_has_matching_source_id():
    result = answer("What are support hours?", DOCS)
    assert result["sources"] == ["policy-a"]
    assert "9 to 5" in result["answer"]


def test_agentic_retrieval_is_bounded_and_handles_empty_query():
    result = agentic_answer("?", DOCS, max_queries=2)
    assert result["sources"] == []
    assert result["queries_used"] <= 2
    with pytest.raises(ValueError):
        retrieve("support", DOCS, top_k=0)
