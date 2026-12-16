"""Experiment 5: build a source-tracked passage index."""

import html
import json
from html.parser import HTMLParser
from pathlib import Path


QUESTION_PATH = Path("documents/stackoverflow_list_comprehension.json")
ANSWERS_PATH = Path("documents/stackoverflow_answers.json")
OUTPUT_PATH = Path("documents/stackoverflow_passages.json")

WORDS_PER_PASSAGE = 120
OVERLAP_WORDS = 20
SOURCE_URL = "https://stackoverflow.com/questions/34835951"


class VisibleTextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        self.parts.append(data)

    def text(self) -> str:
        return " ".join(self.parts)


def html_to_text(value: str) -> str:
    parser = VisibleTextParser()
    parser.feed(html.unescape(value))
    return " ".join(parser.text().split())


def split_into_passages(text: str) -> list[str]:
    words = text.split()
    passages: list[str] = []
    start = 0

    while start < len(words):
        end = min(start + WORDS_PER_PASSAGE, len(words))
        passages.append(" ".join(words[start:end]))

        if end == len(words):
            break

        start = end - OVERLAP_WORDS

    return passages


def add_passages(
    passages: list[dict[str, object]],
    section: str,
    text: str,
) -> None:
    for part_number, passage_text in enumerate(
        split_into_passages(text),
        start=1,
    ):
        if passage_text:
            passages.append(
                {
                    "passage_id": f"{section}_{part_number}",
                    "source": SOURCE_URL,
                    "section": section,
                    "text": passage_text,
                }
            )


def main() -> None:
    question_payload = json.loads(
        QUESTION_PATH.read_text(encoding="utf-8")
    )
    answers_payload = json.loads(
        ANSWERS_PATH.read_text(encoding="utf-8")
    )

    question = question_payload["items"][0]
    passages: list[dict[str, object]] = []

    add_passages(
        passages,
        "question",
        html_to_text(question.get("body", "")),
    )

    for answer_number, answer in enumerate(
        answers_payload.get("items", []),
        start=1,
    ):
        add_passages(
            passages,
            f"answer_{answer_number}",
            html_to_text(answer.get("body", "")),
        )

    OUTPUT_PATH.write_text(
        json.dumps(passages, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"output: {OUTPUT_PATH}")
    print(f"passage_count: {len(passages)}")

    for passage in passages[:5]:
        print(
            f"{passage['passage_id']}: "
            f"{passage['text'][:140]}..."
        )


if __name__ == "__main__":
    main()