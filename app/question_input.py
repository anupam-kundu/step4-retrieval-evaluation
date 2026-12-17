"""Validate user questions before retrieval."""

import sys


def validate_question(value: str) -> str:
    question = value.strip()

    if not question:
        raise ValueError(
            "Please enter a question about the indexed document."
        )

    return question


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(
            'Usage: python app/question_input.py "your question"'
        )

    try:
        question = validate_question(sys.argv[1])
    except ValueError as error:
        print("status: rejected")
        print(f"message: {error}")
        raise SystemExit(1) from error

    print("status: accepted")
    print(f"question: {question}")


if __name__ == "__main__":
    main()