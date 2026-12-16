"""Experiment 8: create a small evaluation set from the source document."""

import json
from pathlib import Path


OUTPUT_PATH = Path("documents/evaluation_questions.json")


QUESTIONS = [
    {
        "id": "q01",
        "question": "What is a list comprehension in Python?",
        "expected_sections": ["answer_1", "answer_5"],
        "expected_topics": ["definition"],
    },
    {
        "id": "q02",
        "question": "What does [x ** 2 for x in range(10)] produce?",
        "expected_sections": ["question", "answer_1"],
        "expected_topics": ["example_output"],
    },
    {
        "id": "q03",
        "question": "How can a list comprehension be rewritten using a regular for loop?",
        "expected_sections": ["answer_1"],
        "expected_topics": ["equivalent_loop"],
    },
    {
        "id": "q04",
        "question": "Why are list comprehensions considered concise?",
        "expected_sections": ["answer_1", "answer_5"],
        "expected_topics": ["conciseness"],
    },
    {
        "id": "q05",
        "question": "How can a list comprehension filter values from a sequence?",
        "expected_sections": ["answer_1"],
        "expected_topics": ["filtering"],
    },
    {
        "id": "q06",
        "question": "What list is produced by [x for x in range(10) if x % 2]?",
        "expected_sections": ["answer_1"],
        "expected_topics": ["filtering", "example_output"],
    },
    {
        "id": "q07",
        "question": "How can map() and lambda be used instead of a list comprehension?",
        "expected_sections": ["answer_1"],
        "expected_topics": ["map_lambda"],
    },
    {
        "id": "q08",
        "question": "What is a dictionary comprehension?",
        "expected_sections": ["answer_1"],
        "expected_topics": ["dictionary_comprehension"],
    },
    {
        "id": "q09",
        "question": "Give the general form of a dictionary comprehension.",
        "expected_sections": ["answer_1"],
        "expected_topics": ["dictionary_comprehension"],
    },
    {
        "id": "q10",
        "question": "What are set comprehensions?",
        "expected_sections": ["answer_1", "answer_5"],
        "expected_topics": ["set_comprehension"],
    },
    {
        "id": "q11",
        "question": "Does Python have tuple comprehensions?",
        "expected_sections": ["answer_2"],
        "expected_topics": ["tuple_comprehension"],
    },
    {
        "id": "q12",
        "question": "What is a generator expression?",
        "expected_sections": ["answer_1", "answer_2"],
        "expected_topics": ["generator_expression"],
    },
    {
        "id": "q13",
        "question": "What does (i for i in range(5)) return?",
        "expected_sections": ["answer_1"],
        "expected_topics": ["generator_expression"],
    },
    {
        "id": "q14",
        "question": "How does a generator expression differ from a list comprehension?",
        "expected_sections": ["answer_1", "answer_2"],
        "expected_topics": ["generator_expression"],
    },
    {
        "id": "q15",
        "question": "Why can list comprehensions improve readability?",
        "expected_sections": ["answer_1", "answer_5"],
        "expected_topics": ["readability"],
    },
    {
        "id": "q16",
        "question": "Why can list comprehensions improve maintainability?",
        "expected_sections": ["answer_5"],
        "expected_topics": ["maintainability"],
    },
    {
        "id": "q17",
        "question": "What does the expression n ** 2 calculate in the examples?",
        "expected_sections": ["answer_5"],
        "expected_topics": ["squaring"],
    },
    {
        "id": "q18",
        "question": "What is the difference between declaring a list and specifying how to build it?",
        "expected_sections": ["answer_5"],
        "expected_topics": ["declarative_style"],
    },
    {
        "id": "q19",
        "question": "Can comprehensions be used with dictionaries and sets as well as lists?",
        "expected_sections": ["answer_1", "answer_5"],
        "expected_topics": ["comprehension_types"],
    },
    {
        "id": "q20",
        "question": "What kinds of operations can be applied to members of an iterable in a list comprehension?",
        "expected_sections": ["answer_1"],
        "expected_topics": ["iterables", "transformation"],
    },
]


def main() -> None:
    OUTPUT_PATH.write_text(
        json.dumps(QUESTIONS, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"output: {OUTPUT_PATH}")
    print(f"question_count: {len(QUESTIONS)}")
    print(f"first_question: {QUESTIONS[0]['question']}")


if __name__ == "__main__":
    main()