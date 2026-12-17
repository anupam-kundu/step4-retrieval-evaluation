"""Inspect retrieval relevance without generating an answer."""

import json
import sys
from pathlib import Path

from openai import OpenAI

from config import load_config
from question_input import validate_question
from retrieval import retrieve_passages


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(
            'Usage: python app/inspect_relevance.py "your question"'
        )

    try:
        question = validate_question(sys.argv[1])
    except ValueError as error:
        print(f"message: {error}")
        raise SystemExit(1) from error

    config = load_config()

    passages = json.loads(
        PASSAGES_PATH.read_text(encoding="utf-8")
    )

    client = OpenAI(
        base_url=config["base_url"],
        api_key="lm-studio",
    )

    retrieved = retrieve_passages(
        client=client,
        embedding_model=config["embedding_model"],
        question=question,
        passages=passages,
    )

    print(f"question: {question}")

    for rank, (score, passage) in enumerate(
        retrieved,
        start=1,
    ):
        print()
        print(f"rank: {rank}")
        print(f"similarity: {score:.6f}")
        print(f"passage_id: {passage['passage_id']}")
        print(f"source: {passage['source']}")


if __name__ == "__main__":
    main()