"""Experiment 10: inspect failed evaluation cases."""

import json
from pathlib import Path


REPORT_PATH = Path("documents/evaluation_report.json")


def main() -> None:
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    failures = [
        result
        for result in report["results"]
        if result["failure_reasons"]
    ]

    print(f"failure_count: {len(failures)}")

    for result in failures:
        print()
        print(f"id: {result['id']}")
        print(f"question: {result['question']}")
        print(f"expected_sections: {result['expected_sections']}")
        print(f"failure_reasons: {result['failure_reasons']}")
        print(f"answer: {result['answer']}")

        print("retrieved_sources:")
        for source in result["retrieved_sources"]:
            print(
                f"- {source['passage_id']} "
                f"(section={source['section']}, "
                f"similarity={source['similarity']})"
            )


if __name__ == "__main__":
    main()