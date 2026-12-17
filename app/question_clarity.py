"""Detect clearly incomplete or vague questions."""

import re
import sys


VAGUE_REFERENCES = {
    "it",
    "this",
    "that",
    "these",
    "those",
    "they",
    "them",
}


def check_clarity(question: str) -> tuple[str, str]:
    words = re.findall(r"[A-Za-z0-9']+", question.lower())

    if not words:
        return (
            "empty",
            "Please enter a question about the indexed document.",
        )

    if len(words) <= 4 and VAGUE_REFERENCES.intersection(words):
        return (
            "unclear",
            "Please ask a complete question, such as "
            '"What is a list comprehension?"',
        )

    return ("clear", "The question is specific enough to evaluate.")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(
            'Usage: python app/question_clarity.py "your question"'
        )

    status, message = check_clarity(sys.argv[1])

    print(f"status: {status}")
    print(f"message: {message}")


if __name__ == "__main__":
    main()