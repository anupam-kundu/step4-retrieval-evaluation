"""Experiment 3: extract and chunk a downloaded Stack Exchange document."""

import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path


INPUT_PATH = Path("documents/stackoverflow_list_comprehension.json")
OUTPUT_PATH = Path("documents/stackoverflow_passages.json")
WORDS_PER_PASSAGE = 120
OVERLAP_WORDS = 20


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
    text = " ".join(parser.text().split())
    return text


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


def main() -> None:
    payload = json.loads(INPUT_PATH.read_text(encoding="utf-8"))

    if not payload.get("items"):
        raise ValueError("The downloaded JSON contains no question.")

    question = payload["items"][0]
    source_url = "https://stackoverflow.com/questions/34835951"

    sections: list[tuple[str, str]] = [
        ("question", html_to_text(question.get("body", ""))),
    ]

    for answer_number, answer in enumerate(question.get("answers", []), start=1):
        sections.append(
            (
                f"answer_{answer_number}",
                html_to_text(answer.get("body", "")),
            )
        )

    passages: list[dict[str, object]] = []

    for section_name, section_text in sections:
        for part_number, passage_text in enumerate(
            split_into_passages(section_text),
            start=1,
        ):
            if passage_text:
                passages.append(
                    {
                        "passage_id": f"{section_name}_{part_number}",
                        "source": source_url,
                        "section": section_name,
                        "text": passage_text,
                    }
                )

    OUTPUT_PATH.write_text(
        json.dumps(passages, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"input: {INPUT_PATH}")
    print(f"output: {OUTPUT_PATH}")
    print(f"passage_count: {len(passages)}")
    for passage in passages[:3]:
        print(f"{passage['passage_id']}: {passage['text'][:160]}...")


if __name__ == "__main__":
    main()