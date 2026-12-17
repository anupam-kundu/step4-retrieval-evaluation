"""Retrieve source passages for a user question."""

import json
import math
from pathlib import Path

from openai import OpenAI

from config import load_config


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
TOP_K = 3


def cosine_similarity(
    first: list[float],
    second: list[float],
) -> float:
    dot_product = sum(a * b for a, b in zip(first, second))
    first_length = math.sqrt(sum(value * value for value in first))
    second_length = math.sqrt(sum(value * value for value in second))

    if first_length == 0 or second_length == 0:
        raise ValueError("Cannot compare a zero-length embedding.")

    return dot_product / (first_length * second_length)


def retrieve_passages(
    client: OpenAI,
    embedding_model: str,
    question: str,
    passages: list[dict[str, object]],
) -> list[tuple[float, dict[str, object]]]:
    passage_response = client.embeddings.create(
        model=embedding_model,
        input=[str(passage["text"]) for passage in passages],
    )

    question_response = client.embeddings.create(
        model=embedding_model,
        input=[question],
    )

    question_vector = question_response.data[0].embedding
    scored_passages = []

    for passage, embedding_item in zip(
        passages,
        passage_response.data,
    ):
        score = cosine_similarity(
            question_vector,
            embedding_item.embedding,
        )
        scored_passages.append((score, passage))

    scored_passages.sort(
        key=lambda item: item[0],
        reverse=True,
    )

    return scored_passages[:TOP_K]


def main() -> None:
    config = load_config()
    question = "What is a list comprehension in Python?"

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
    print(f"retrieved_count: {len(retrieved)}")

    for rank, (score, passage) in enumerate(
        retrieved,
        start=1,
    ):
        print()
        print(f"rank: {rank}")
        print(f"passage_id: {passage['passage_id']}")
        print(f"similarity: {score:.6f}")
        print(f"source: {passage['source']}")


if __name__ == "__main__":
    main()