"""Application configuration loaded from environment variables."""

import os


REQUIRED_SETTINGS = (
    "LM_STUDIO_BASE_URL",
    "LM_STUDIO_CHAT_MODEL",
    "LM_STUDIO_EMBEDDING_MODEL",
)


def load_config() -> dict[str, str]:
    missing = [
        name for name in REQUIRED_SETTINGS
        if not os.environ.get(name)
    ]

    if missing:
        raise RuntimeError(
            "Missing environment variables: " + ", ".join(missing)
        )

    return {
        "base_url": os.environ["LM_STUDIO_BASE_URL"],
        "chat_model": os.environ["LM_STUDIO_CHAT_MODEL"],
        "embedding_model": os.environ["LM_STUDIO_EMBEDDING_MODEL"],
    }


def main() -> None:
    try:
        config = load_config()
    except RuntimeError as error:
        print(f"status: rejected")
        print(f"message: {error}")
        raise SystemExit(1) from error

    print("status: accepted")
    print(f"base_url: {config['base_url']}")
    print(f"chat_model: {config['chat_model']}")
    print(f"embedding_model: {config['embedding_model']}")


if __name__ == "__main__":
    main()