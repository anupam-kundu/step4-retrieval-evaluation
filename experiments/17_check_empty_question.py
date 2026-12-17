"""Experiment 17: handle an empty question before retrieval or generation."""

import sys


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: python experiments/17_check_empty_question.py "
            '"your question"'
        )

    question = sys.argv[1].strip()

    if not question:
        print("status: rejected")
        print("reason: empty_question")
        print("message: Please enter a question about the indexed document.")
        return

    print("status: accepted")
    print(f"question: {question}")
    print("next_step: retrieval_and_answering")


if __name__ == "__main__":
    main()
    