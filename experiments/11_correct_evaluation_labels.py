"""Experiment 11: correct expected source labels from observed evidence."""

import json
from pathlib import Path


INPUT_PATH = Path("documents/evaluation_questions.json")
OUTPUT_PATH = Path("documents/evaluation_questions_v2.json")


def main() -> None:
    questions = json.loads(INPUT_PATH.read_text(encoding="utf-8"))

    for question in questions:
        if question["id"] in {"q08", "q09"}:
            if "answer_5" not in question["expected_sections"]:
                question["expected_sections"].append("answer_5")

    OUTPUT_PATH.write_text(
        json.dumps(questions, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"output: {OUTPUT_PATH}")

    for question in questions:
        if question["id"] in {"q08", "q09"}:
            print(
                f"{question['id']}: "
                f"expected_sections={question['expected_sections']}"
            )


if __name__ == "__main__":
    main()