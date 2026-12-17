"""Measure top retrieval scores across the known evaluation set."""

import json
from pathlib import Path

from openai import OpenAI

from config import load_config
from retrieval import retrieve_passages


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
QUESTIONS_PATH = Path("documents/evaluation_questions_v2.json")


def main() -> None:
    config = load_config()

    passages = json.loads(
        PASSAGES_PATH.read_text(encoding="utf-8")
    )
    questions = json.loads(
        QUESTIONS_PATH.read_text(encoding="utf-8")
    )

    client = OpenAI(
        base_url=config["base_url"],
        api_key="lm-studio",
    )

    print(f"question_count: {len(questions)}")

    for item in questions:
        retrieved = retrieve_passages(
            client=client,
            embedding_model=config["embedding_model"],
            question=item["question"],
            passages=passages,
        )

        top_score, top_passage = retrieved[0]

        print(
            f"{item['id']} "
            f"top_similarity={top_score:.6f} "
            f"top_passage={top_passage['passage_id']}"
        )


if __name__ == "__main__":
    main()