"""Experiment 2: compare two texts using embedding cosine similarity."""

import math
import sys

from openai import OpenAI


BASE_URL = "http://192.168.0.101:8888/v1"
EMBEDDING_MODEL = "text-embedding-nomic-embed-text-v1.5"


def cosine_similarity(first: list[float], second: list[float]) -> float:
    dot_product = sum(a * b for a, b in zip(first, second))
    first_length = math.sqrt(sum(value * value for value in first))
    second_length = math.sqrt(sum(value * value for value in second))

    if first_length == 0 or second_length == 0:
        raise ValueError("Cannot compare a zero-length embedding.")

    return dot_product / (first_length * second_length)


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit(
            "Usage: python experiments/02_compare_embedding_similarity.py "
            '"first text" "second text"'
        )

    first_text, second_text = sys.argv[1], sys.argv[2]

    client = OpenAI(base_url=BASE_URL, api_key="lm-studio")
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=[first_text, second_text],
    )

    first_vector = response.data[0].embedding
    second_vector = response.data[1].embedding
    similarity = cosine_similarity(first_vector, second_vector)

    print(f"first_text: {first_text}")
    print(f"second_text: {second_text}")
    print(f"cosine_similarity: {similarity:.6f}")


if __name__ == "__main__":
    main()