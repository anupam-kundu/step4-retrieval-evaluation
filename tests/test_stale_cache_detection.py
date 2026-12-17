"""Verify that changed passage content is detected as stale."""

import copy
import json
from pathlib import Path

from config import load_config
from retrieval_cached_v2 import load_fresh_cache


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
CACHE_PATH = Path("documents/passage_embeddings_v2.json")


def main() -> None:
    config = load_config()

    passages = json.loads(
        PASSAGES_PATH.read_text(encoding="utf-8")
    )
    cache = json.loads(
        CACHE_PATH.read_text(encoding="utf-8")
    )

    changed_passages = copy.deepcopy(passages)
    changed_passages[0]["text"] = (
        str(changed_passages[0]["text"])
        + " Simulated source change."
    )

    try:
        load_fresh_cache(
            passages=changed_passages,
            cache=cache,
            embedding_model=config["embedding_model"],
        )
    except ValueError as error:
        print("stale_cache_detected: True")
        print(f"message: {error}")
        return

    print("stale_cache_detected: False")
    raise SystemExit(1)


if __name__ == "__main__":
    main()