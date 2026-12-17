"""Smoke-test the local document assistant API."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


BASE_URL = "http://127.0.0.1:8000"


def call_health() -> dict[str, object]:
    request = Request(f"{BASE_URL}/health", method="GET")

    with urlopen(request, timeout=30) as response:
        return {
            "http_status": response.status,
            "body": json.load(response),
        }


def call_question(question: str) -> dict[str, object]:
    body = json.dumps({"question": question}).encode("utf-8")

    request = Request(
        f"{BASE_URL}/ask",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=120) as response:
            return {
                "http_status": response.status,
                "body": json.load(response),
            }
    except HTTPError as error:
        return {
            "http_status": error.code,
            "body": json.load(error),
        }


def main() -> None:
    try:
        health = call_health()
        print(f"health: {health}")

        cases = [
            (
                "in_scope",
                "What is a list comprehension in Python?",
            ),
            (
                "unclear",
                "What about it?",
            ),
            (
                "out_of_scope",
                "What is the capital of France?",
            ),
        ]

        for name, question in cases:
            result = call_question(question)
            body = result["body"]

            print()
            print(f"case: {name}")
            print(f"http_status: {result['http_status']}")
            print(f"application_status: {body.get('status')}")
            print(f"reason: {body.get('reason', 'none')}")

    except URLError as error:
        print(f"connection_error: {error.reason}")
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()