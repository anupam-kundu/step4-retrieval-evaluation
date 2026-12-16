"""Experiment 13: check whether answers mention supporting passage IDs."""

import json
from pathlib import Path


REPORT_PATH = Path("documents/evaluation_report_v2.json")


def main() -> None:
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    citation_failures = []

    for result in report["results"]:
        answer = result["answer"]
        retrieved_ids = [
            source["passage_id"]
            for source in result["retrieved_sources"]
        ]

        cited_ids = [
            passage_id
            for passage_id in retrieved_ids
            if passage_id in answer
        ]

        result["cited_passage_ids"] = cited_ids
        result["citation_present"] = bool(cited_ids)

        if not cited_ids:
            citation_failures.append(result["id"])

    output_path = Path("documents/evaluation_report_with_citations.json")
    output_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"output: {output_path}")
    print(f"question_count: {len(report['results'])}")
    print(f"retrieval_hits: {report['retrieval_hits']}")
    print(f"citation_failures: {len(citation_failures)}")
    print(f"citation_failure_ids: {citation_failures}")


if __name__ == "__main__":
    main()