"""Regression tests for the local document assistant API."""

import json
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen


BASE_URL = "http://127.0.0.1:8000"


def get_health() -> tuple[int, dict[str, object]]:
    request = Request(f"{BASE_URL}/health", method="GET")

    with urlopen(request, timeout=30) as response:
        return response.status, json.load(response)


def post_question(
    question: str,
) -> tuple[int, dict[str, object]]:
    body = json.dumps({"question": question}).encode("utf-8")

    request = Request(
        f"{BASE_URL}/ask",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=120) as response:
            return response.status, json.load(response)
    except HTTPError as error:
        return error.code, json.load(error)


class ApiContractTests(unittest.TestCase):
    def test_health_endpoint(self) -> None:
        status_code, body = get_health()

        self.assertEqual(status_code, 200)
        self.assertEqual(body["status"], "ready")

    def test_in_scope_question_is_answered(self) -> None:
        status_code, body = post_question(
            "What is a list comprehension in Python?"
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(body["status"], "answered")
        self.assertTrue(body["answer"])
        self.assertGreater(len(body["sources"]), 0)

    def test_unclear_question_is_rejected(self) -> None:
        status_code, body = post_question("What about it?")

        self.assertEqual(status_code, 422)
        self.assertEqual(body["status"], "rejected")
        self.assertEqual(body["reason"], "unclear_question")

    def test_out_of_scope_question_is_rejected(self) -> None:
        status_code, body = post_question(
            "What is the capital of France?"
        )

        self.assertEqual(status_code, 422)
        self.assertEqual(body["status"], "rejected")
        self.assertEqual(
            body["reason"],
            "out_of_scope_or_insufficient_evidence",
        )


if __name__ == "__main__":
    unittest.main()