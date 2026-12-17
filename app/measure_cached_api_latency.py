"""Measure API latency when using cached passage embeddings."""

import json
import statistics
import time
from urllib.request import Request, urlopen


URL = "http://127.0.0.1:8000/ask"
QUESTION = "What is a list comprehension in Python?"
REQUEST_COUNT = 5


def main() -> None:
    timings = []

    for request_number in range(1, REQUEST_COUNT + 1):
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
        timings.append(elapsed_ms)

        print(
            f"request={request_number} "
            f"http_status={status_code} "
            f"application_status={payload.get('status')} "
            f"elapsed_ms={elapsed_ms:.2f}"
        )

    print()
    print(f"request_count: {len(timings)}")
    print(f"minimum_ms: {min(timings):.2f}")
    print(f"maximum_ms: {max(timings):.2f}")
    print(f"average_ms: {statistics.mean(timings):.2f}")


if __name__ == "__main__":
    main()