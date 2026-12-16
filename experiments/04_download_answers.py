"""Experiment 4: download answer text for the sample Stack Overflow question."""

import json
from pathlib import Path
from urllib.request import urlopen


QUESTION_ID = "34835951"
API_URL = (
    f"https://api.stackexchange.com/2.3/questions/{QUESTION_ID}/answers"
    "?order=desc&sort=votes&site=stackoverflow&filter=withbody"
)
OUTPUT_PATH = Path("documents/stackoverflow_answers.json")


def main() -> None:
    with urlopen(API_URL) as response:
        payload = json.load(response)

    OUTPUT_PATH.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    answers = payload.get("items", [])
    print(f"output: {OUTPUT_PATH}")
    print(f"answer_count: {len(answers)}")

    for answer_number, answer in enumerate(answers[:3], start=1):
        body_preview = " ".join(answer.get("body", "").split())[:160]
        print(f"answer_{answer_number}: {body_preview}...")


if __name__ == "__main__":
    main()