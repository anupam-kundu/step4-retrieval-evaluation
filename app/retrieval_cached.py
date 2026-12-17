"""Retrieve passages using precomputed passage embeddings."""

import json
import math
import sys
from pathlib import Path

from openai import OpenAI

from config import load_config


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
CACHE_PATH = Path("documents/passage_embeddings.json")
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


def retrieve_passages_cached(
    client: OpenAI,
    embedding_model: str,
    question: str,
    passages: list[dict[str, object]],
    cache: dict[str, object],
) -> list[tuple[float, dict[str, object]]]:
    cached_items = cache["passages"]

    passage_by_id = {
        str(passage["passage_id"]): passage
        for passage in passages
    }

    cached_ids = {
        str(item["passage_id"])
        for item in cached_items
    }

    if cached_ids != set(passage_by_id):
        raise ValueError(
            "Embedding cache does not match the passage index."
        )

    question_response = client.embeddings.create(
        model=embedding_model,
        input=[question],
    )

    question_vector = question_response.data[0].embedding
    scored_passages = []

    for item in cached_items:
        passage_id = str(item["passage_id"])
        passage = passage_by_id[passage_id]

        score = cosine_similarity(
            question_vector,
            item["embedding"],
        )

        scored_passages.append((score, passage))

    scored_passages.sort(
        key=lambda item: item[0],
        reverse=True,
    )

    return scored_passages[:TOP_K]


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(
            'Usage: python app/retrieval_cached.py "your question"'
        )

    config = load_config()

    passages = json.loads(
        PASSAGES_PATH.read_text(encoding="utf-8")
    )
    cache = json.loads(
        CACHE_PATH.read_text(encoding="utf-8")
    )

    if cache["embedding_model"] != config["embedding_model"]:
        raise ValueError(
            "Cache model does not match configured embedding model."
        )

    client = OpenAI(
        base_url=config["base_url"],
        api_key="lm-studio",
    )

    retrieved = retrieve_passages_cached(
        client=client,
        embedding_model=config["embedding_model"],
        question=sys.argv[1],
        passages=passages,
        cache=cache,
    )

    print(f"question: {sys.argv[1]}")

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