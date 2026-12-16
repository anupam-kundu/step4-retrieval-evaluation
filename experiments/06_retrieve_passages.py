"""Experiment 6: retrieve the most relevant passages for a question."""

import json
import math
import sys
from pathlib import Path

from openai import OpenAI


BASE_URL = "http://192.168.0.101:8888/v1"
EMBEDDING_MODEL = "text-embedding-nomic-embed-text-v1.5"
PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
TOP_K = 3


def cosine_similarity(first: list[float], second: list[float]) -> float:
    dot_product = sum(a * b for a, b in zip(first, second))
    first_length = math.sqrt(sum(value * value for value in first))
    second_length = math.sqrt(sum(value * value for value in second))

    if first_length == 0 or second_length == 0:
        raise ValueError("Cannot compare a zero-length embedding.")

    return dot_product / (first_length * second_length)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: python experiments/06_retrieve_passages.py "
            '"your question"'
        )

    query = sys.argv[1]
    passages = json.loads(PASSAGES_PATH.read_text(encoding="utf-8"))

    client = OpenAI(base_url=BASE_URL, api_key="lm-studio")

    passage_response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=[passage["text"] for passage in passages],
    )
    query_response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=[query],
    )

    query_vector = query_response.data[0].embedding
    scored_passages = []

    for passage, embedding_item in zip(passages, passage_response.data):
        score = cosine_similarity(
            query_vector,
            embedding_item.embedding,
        )
        scored_passages.append((score, passage))

    scored_passages.sort(key=lambda item: item[0], reverse=True)

    print(f"query: {query}")
    print(f"passage_count: {len(passages)}")
    print(f"top_k: {TOP_K}")

    for rank, (score, passage) in enumerate(
        scored_passages[:TOP_K],
        start=1,
    ):
        print()
        print(f"rank: {rank}")
        print(f"score: {score:.6f}")
        print(f"passage_id: {passage['passage_id']}")
        print(f"source: {passage['source']}")
        print(f"text: {passage['text']}")


if __name__ == "__main__":
    main()