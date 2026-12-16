"""Experiment 1: verify that LM Studio returns an embedding vector."""

from openai import OpenAI


BASE_URL = "http://192.168.0.101:8888/v1"
EMBEDDING_MODEL = "text-embedding-nomic-embed-text-v1.5"


def main() -> None:
    client = OpenAI(base_url=BASE_URL, api_key="lm-studio")
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=["retrieval smoke test"],
    )

    vector = response.data[0].embedding
    print(f"model: {response.model}")
    print(f"vector_length: {len(vector)}")
    print(f"first_five_values: {vector[:5]}")


if __name__ == "__main__":
    main()