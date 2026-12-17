"""Tests for malformed and incomplete API requests."""

import json
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen


API_URL = "http://127.0.0.1:8000/ask"


def post_raw(body: str) -> tuple[int, dict[str, object]]:
    request = Request(
        API_URL,
        data=body.encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=30) as response:
            return response.status, json.load(response)
    except HTTPError as error:
        return error.code, json.load(error)


class InvalidRequestTests(unittest.TestCase):
    def test_invalid_json_is_rejected(self) -> None:
        status_code, body = post_raw("{not valid json")

        self.assertEqual(status_code, 400)
        self.assertEqual(body["reason"], "invalid_json")

    def test_missing_question_is_rejected(self) -> None:
        status_code, body = post_raw(
            json.dumps({"wrong_field": "hello"})
        )

        self.assertEqual(status_code, 400)
        self.assertEqual(body["reason"], "missing_question")


if __name__ == "__main__":
    unittest.main()