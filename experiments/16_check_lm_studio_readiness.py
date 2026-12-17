"""Experiment 16: check LM Studio connectivity and required model IDs."""

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


BASE_URL = os.environ.get(
    "LM_STUDIO_BASE_URL",
    "http://192.168.0.101:8888/v1",
).rstrip("/")
REQUIRED_MODELS = {
    "chat": os.environ.get(
        "LM_STUDIO_CHAT_MODEL",
        "qwen2.5-1.5b-instruct-mlx",
    ),
    "embedding": os.environ.get(
        "LM_STUDIO_EMBEDDING_MODEL",
        "text-embedding-nomic-embed-text-v1.5",
    ),
}


def main() -> None:
    request = Request(f"{BASE_URL}/models", method="GET")

    try:
        with urlopen(request, timeout=10) as response:
            payload = json.load(response)
    except HTTPError as error:
        raise SystemExit(
            f"server_error: HTTP {error.code} from {BASE_URL}/models"
        ) from error
    except URLError as error:
        raise SystemExit(
            f"connection_error: could not reach {BASE_URL}/models; "
            f"reason={error.reason}"
        ) from error

    available_ids = {
        item.get("id")
        for item in payload.get("data", [])
        if item.get("id")
    }

    print(f"base_url: {BASE_URL}")
    print(f"available_model_count: {len(available_ids)}")

    for role, model_id in REQUIRED_MODELS.items():
        status = "found" if model_id in available_ids else "missing"
        print(f"{role}_model: {model_id}")
        print(f"{role}_model_status: {status}")

    missing_roles = [
        role
        for role, model_id in REQUIRED_MODELS.items()
        if model_id not in available_ids
    ]

    if missing_roles:
        print(f"readiness: not_ready; missing_roles={missing_roles}")
        raise SystemExit(1)

    print("readiness: ready")


if __name__ == "__main__":
    main()
