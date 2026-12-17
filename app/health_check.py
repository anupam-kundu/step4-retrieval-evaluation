"""Check the configured LM Studio server and required models."""

import json
from urllib.request import Request, urlopen

from config import load_config


def main() -> None:
    config = load_config()
    request = Request(f"{config['base_url']}/models", method="GET")

    with urlopen(request, timeout=10) as response:
        payload = json.load(response)

    available_models = {
        item["id"]
        for item in payload.get("data", [])
        if item.get("id")
    }

    required_models = {
        config["chat_model"],
        config["embedding_model"],
    }

    missing_models = required_models - available_models

    print("status: ready")
    print(f"available_model_count: {len(available_models)}")

    if missing_models:
        print(f"missing_models: {sorted(missing_models)}")
        raise SystemExit(1)

    print("required_models: found")


if __name__ == "__main__":
    main()