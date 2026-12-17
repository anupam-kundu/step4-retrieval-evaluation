"""Automated tests for embedding-cache freshness."""

import copy
import json
import unittest
from pathlib import Path

from config import load_config
from retrieval_cached_v2 import load_fresh_cache


PASSAGES_PATH = Path("documents/stackoverflow_passages.json")
CACHE_PATH = Path("documents/passage_embeddings_v2.json")


class CacheFreshnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.config = load_config()
        cls.passages = json.loads(
            PASSAGES_PATH.read_text(encoding="utf-8")
        )
        cls.cache = json.loads(
            CACHE_PATH.read_text(encoding="utf-8")
        )

    def test_current_cache_is_fresh(self) -> None:
        fresh_cache = load_fresh_cache(
            passages=self.passages,
            cache=self.cache,
            embedding_model=self.config["embedding_model"],
        )

        self.assertEqual(
            fresh_cache["passage_fingerprint"],
            self.cache["passage_fingerprint"],
        )

    def test_changed_passage_is_rejected(self) -> None:
        changed_passages = copy.deepcopy(self.passages)
        changed_passages[0]["text"] = (
            str(changed_passages[0]["text"])
            + " Simulated source change."
        )

        with self.assertRaisesRegex(
            ValueError,
            "fingerprint does not match",
        ):
            load_fresh_cache(
                passages=changed_passages,
                cache=self.cache,
                embedding_model=self.config["embedding_model"],
            )


if __name__ == "__main__":
    unittest.main()
    