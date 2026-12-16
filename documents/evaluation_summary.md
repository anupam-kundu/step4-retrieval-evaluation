# Step 4 Evaluation Summary

## Dataset

- Evaluation questions: 20
- Source: Stack Overflow question and answers
- Passage count: 21

## Retrieval

- Retrieval hits: 20/20
- Retrieval hit rate: 100.0%

## Citation check

- Answers with model-written passage IDs: 3/20
- Answers without model-written passage IDs: 17/20

The application now prints retrieved passage IDs and source URLs deterministically after every answer.

## Failure report

- The first evaluation reported two failures for dictionary comprehension questions.
- Inspection showed that the retrieved `answer_5` passages were relevant, but the evaluation labels expected only `answer_1`.
- The expected source labels were corrected and the evaluation was rerun.
- The corrected evaluation achieved a 100% retrieval hit rate.

## Limitations

- The retrieval check uses expected source sections as a proxy for relevance.
- Answer factuality still requires manual review.
- Citation display is guaranteed by the application output, not by the language model's wording.
