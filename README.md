## RAG and Agentic RAG

A dependency-free, extractive retrieval-augmented generation example with source IDs and a bounded agentic retrieval loop. It uses only a fictional knowledge base and does not call an LLM or network service.

## Setup and run

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
python -m retrieval.demo examples/knowledge.json "What is the fictional service's support window?"
```

The simple token-overlap retriever is an educational baseline, not a semantic search system. The agentic example can issue at most two retrieval queries and returns source IDs with extracted evidence.

## Data and limitations

`examples/knowledge.json` contains hand-authored fictional policy text. It has no personal data and is not sourced from a real organization. Answers are snippets, not model-generated claims. Retrieval can miss relevant facts, and source attribution does not prove factual correctness or entailment. No provider, embeddings, vector database, or external LLM was tested.

## AI-assisted disclosure

Initial code and docs were AI-assisted and reviewed against deterministic tests; tests check retrieval, citations, and loop bounds only. No answer-quality or safety performance is claimed. Review all generated material before use.

## License

MIT.
Local RAG and agentic retrieval examples with source attribution and safe tool boundaries.
