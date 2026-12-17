"""Check whether the embedding cache matches the current passage index."""

import hashlib
import json
from pathlib import Path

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
    cache = json.loads(
        CACHE_PATH.read_text(encoding="utf-8")
    )

    current_fingerprint = passage_fingerprint(passages)

    model_matches = (
        cache["embedding_model"] == config["embedding_model"]
    )
    count_matches = (
        cache["passage_count"] == len(passages)
    )
    fingerprint_matches = (
        cache["passage_fingerprint"] == current_fingerprint
    )

    print(f"model_matches: {model_matches}")
    print(f"passage_count_matches: {count_matches}")
    print(f"fingerprint_matches: {fingerprint_matches}")

    if model_matches and count_matches and fingerprint_matches:
        print("cache_status: fresh")
        return

    print("cache_status: stale")
    raise SystemExit(1)


if __name__ == "__main__":
    main()