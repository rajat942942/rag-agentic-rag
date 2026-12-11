import json
import sys
from pathlib import Path

from retrieval.core import Document, agentic_answer, answer


def main() -> None:
    if len(sys.argv) < 3:
        raise SystemExit('usage: python -m retrieval.demo examples/knowledge.json "question"')
    payload = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    documents = [Document(**row) for row in payload]
    question = " ".join(sys.argv[2:])
    print({"standard": answer(question, documents), "agentic": agentic_answer(question, documents)})


if __name__ == "__main__":
    main()
