"""Build a reusable embedding cache for indexed passages."""

import json
from pathlib import Path

from openai import OpenAI

from config import load_config


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
CACHE_PATH = Path("documents/passage_embeddings.json")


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

    vector_length = len(response.data[0].embedding)

    print(f"output: {CACHE_PATH}")
    print(f"passage_count: {len(passages)}")
    print(f"vector_length: {vector_length}")
    print(f"embedding_model: {config['embedding_model']}")


if __name__ == "__main__":
    main()