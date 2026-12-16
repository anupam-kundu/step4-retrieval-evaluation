"""Experiment 12: rerun evaluation with corrected source labels."""

import importlib.util
from pathlib import Path


RUNNER_PATH = Path("experiments/09_run_evaluation.py")
QUESTIONS_PATH = Path("documents/evaluation_questions_v2.json")
REPORT_PATH = Path("documents/evaluation_report_v2.json")


def main() -> None:
    spec = importlib.util.spec_from_file_location(
        "evaluation_runner",
        RUNNER_PATH,
    )

    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the evaluation runner.")

    runner = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runner)

    runner.QUESTIONS_PATH = QUESTIONS_PATH
    runner.REPORT_PATH = REPORT_PATH
    runner.main()


if __name__ == "__main__":
    main()