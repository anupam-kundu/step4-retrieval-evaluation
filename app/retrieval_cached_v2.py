"""Retrieve passages only when the embedding cache is fresh."""

import json
import sys
from pathlib import Path

from openai import OpenAI

from check_cache_freshness import passage_fingerprint
from config import load_config
from retrieval_cached import retrieve_passages_cached


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
CACHE_PATH = Path("documents/passage_embeddings_v2.json")


def load_fresh_cache(
    passages: list[dict[str, object]],
    cache: dict[str, object],
    embedding_model: str,
) -> dict[str, object]:
    if cache["embedding_model"] != embedding_model:
        raise ValueError(
            "Cache model does not match configured embedding model."
        )

    if cache["passage_count"] != len(passages):
        raise ValueError(
            "Cache passage count does not match the passage index."
        )

    if cache["passage_fingerprint"] != passage_fingerprint(passages):
        raise ValueError(
            "Cache fingerprint does not match the passage index."
        )

    return cache


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(
            'Usage: python app/retrieval_cached_v2.py "your question"'
        )

    config = load_config()

    passages = json.loads(
        PASSAGES_PATH.read_text(encoding="utf-8")
    )
    cache = json.loads(
        CACHE_PATH.read_text(encoding="utf-8")
    )

    fresh_cache = load_fresh_cache(
        passages=passages,
        cache=cache,
        embedding_model=config["embedding_model"],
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
        cache=fresh_cache,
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