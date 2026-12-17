"""Measure one local API response time."""

import json
import time
from urllib.request import Request, urlopen


URL = "http://127.0.0.1:8000/ask"
QUESTION = "What is a list comprehension in Python?"


def main() -> None:
    body = json.dumps({"question": QUESTION}).encode("utf-8")

    request = Request(
        URL,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    started = time.perf_counter()

    with urlopen(request, timeout=120) as response:
        payload = json.load(response)
        status_code = response.status

    elapsed_ms = (time.perf_counter() - started) * 1000

    print(f"http_status: {status_code}")
    print(f"application_status: {payload.get('status')}")
    print(f"elapsed_ms: {elapsed_ms:.2f}")


if __name__ == "__main__":
    main()