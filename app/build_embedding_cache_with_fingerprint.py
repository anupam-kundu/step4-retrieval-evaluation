"""Build an embedding cache with passage-index metadata."""

import hashlib
import json
from pathlib import Path

from openai import OpenAI

from config import load_config


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
CACHE_PATH = Path("documents/passage_embeddings_v2.json")


def passage_fingerprint(
    passages: list[dict[str, object]],
) -> str:
    digest = hashlib.sha256()

    for passage in passages:
        digest.update(
            str(passage["passage_id"]).encode("utf-8")
        )
        digest.update(b"\0")
        digest.update(
            str(passage["text"]).encode("utf-8")
        )
        digest.update(b"\n")

    return digest.hexdigest()


def main() -> None:
    config = load_config()

    passages = json.loads(
        PASSAGES_PATH.read_text(encoding="utf-8")
    )

    client = OpenAI(
        base_url=config["base_url"],
        api_key="lm-studio",
    )

    response = client.embeddings.create(
        model=config["embedding_model"],
        input=[str(passage["text"]) for passage in passages],
    )

    cache = {
        "embedding_model": config["embedding_model"],
        "passage_count": len(passages),
        "passage_fingerprint": passage_fingerprint(passages),
        "passages": [
            {
                "passage_id": passage["passage_id"],
                "embedding": embedding_item.embedding,
            }
            for passage, embedding_item in zip(
                passages,
                response.data,
            )
        ],
    }

    CACHE_PATH.write_text(
        json.dumps(cache),
        encoding="utf-8",
    )

    print(f"output: {CACHE_PATH}")
    print(f"passage_count: {len(passages)}")
    print(f"passage_fingerprint: {cache['passage_fingerprint']}")
    print(f"embedding_model: {config['embedding_model']}")


if __name__ == "__main__":
    main()