"""Measure retrieval latency using the embedding cache."""

import json
import time
from pathlib import Path

from openai import OpenAI

from config import load_config
from retrieval_cached import retrieve_passages_cached


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
CACHE_PATH = Path("documents/passage_embeddings.json")
QUESTION = "What is a list comprehension in Python?"


def main() -> None:
    config = load_config()

    passages = json.loads(
        PASSAGES_PATH.read_text(encoding="utf-8")
    )
    cache = json.loads(
        CACHE_PATH.read_text(encoding="utf-8")
    )

    client = OpenAI(
        base_url=config["base_url"],
        api_key="lm-studio",
    )

    started = time.perf_counter()

    retrieved = retrieve_passages_cached(
        client=client,
        embedding_model=config["embedding_model"],
        question=QUESTION,
        passages=passages,
        cache=cache,
    )

    elapsed_ms = (time.perf_counter() - started) * 1000

    print(f"retrieved_count: {len(retrieved)}")
    print(f"cached_retrieval_ms: {elapsed_ms:.2f}")


if __name__ == "__main__":
    main()