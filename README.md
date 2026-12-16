# Step 4: Retrieval and Evaluation

This project builds a small document question-answering assistant using a local LM Studio server.

The assistant follows this flow:

```text
source document
    -> extracted passages
    -> embeddings
    -> similarity retrieval
    -> language-model answer
    -> displayed source passages
    -> evaluation and failure report
```

## Requirements

- Python 3
- An active virtual environment
- The `openai` Python package
- A reachable LM Studio OpenAI-compatible server
- A chat model:
  `qwen2.5-1.5b-instruct-mlx`
- An embedding model:
  `text-embedding-nomic-embed-text-v1.5`

The experiments use this LM Studio base URL:

```text
http://192.168.0.101:8888/v1
```

Install the Python client if needed:

```bash
python -m pip install openai
```

Check that the server is reachable:

```bash
curl -i http://192.168.0.101:8888/v1/models
```

The server should list both the chat model and the embedding model.

## Project structure

```text
step4-retrieval-evaluation/
├── README.md
├── documents/
│   ├── stackoverflow_list_comprehension.json
│   ├── stackoverflow_answers.json
│   ├── stackoverflow_passages.json
│   ├── evaluation_questions.json
│   ├── evaluation_questions_v2.json
│   ├── evaluation_report.json
│   ├── evaluation_report_v2.json
│   ├── evaluation_report_with_citations.json
│   └── evaluation_summary.md
└── experiments/
    ├── 01_embedding_smoke_test.py
    ├── 02_compare_embedding_similarity.py
    ├── 03_extract_and_chunk_document.py
    ├── 04_download_answers.py
    ├── 05_build_passage_index.py
    ├── 06_retrieve_passages.py
    ├── 07_answer_with_retrieved_evidence.py
    ├── 08_create_evaluation_set.py
    ├── 09_run_evaluation.py
    ├── 10_inspect_failures.py
    ├── 11_correct_evaluation_labels.py
    ├── 12_run_evaluation_v2.py
    ├── 13_check_evaluation_citations.py
    ├── 14_answer_with_deterministic_sources.py
    └── 15_write_evaluation_summary.py
```

## Experiment 1: embedding smoke test

File: `experiments/01_embedding_smoke_test.py`

Run:

```bash
python experiments/01_embedding_smoke_test.py
```

This sends one short string to the embedding endpoint and prints:

- the model that handled the request;
- the length of the returned vector;
- the first five vector values.

The successful run returned a vector of length `768`. The values themselves are not meaningful individually; the vector is useful when compared with another vector.

## Experiment 2: compare embedding similarity

File: `experiments/02_compare_embedding_similarity.py`

Run:

```bash
python experiments/02_compare_embedding_similarity.py \
  "A document assistant retrieves relevant passages." \
  "Relevant passages help a document assistant answer questions."
```

This creates embeddings for two command-line strings and calculates cosine similarity. A higher score generally means the two strings are closer in the embedding space.

This is the basic ranking operation used later by retrieval.

## Preparing the source document

The project uses a public Stack Overflow question about Python list comprehensions as a sample source.

Download the question through the Stack Exchange API:

```bash
curl -fL "https://api.stackexchange.com/2.3/questions/34835951?order=desc&sort=activity&site=stackoverflow&filter=withbody" \
  -o documents/stackoverflow_list_comprehension.json
```

The source page is:

```text
https://stackoverflow.com/questions/34835951
```

## Experiment 3: initial extraction and chunking

File: `experiments/03_extract_and_chunk_document.py`

Run:

```bash
python experiments/03_extract_and_chunk_document.py
```

This experiment:

1. reads the downloaded question JSON;
2. removes HTML markup from the question body;
3. splits the text into passages of up to 120 words;
4. keeps a 20-word overlap between neighboring passages;
5. writes `documents/stackoverflow_passages.json`.

The first API response contained the question but not the answer bodies, so this initial run produced one question passage.

## Experiment 4: download answers

File: `experiments/04_download_answers.py`

Run:

```bash
python experiments/04_download_answers.py
```

This calls the Stack Exchange answers endpoint for the same question and saves:

```text
documents/stackoverflow_answers.json
```

The downloaded response contained six answers.

## Experiment 5: build the passage index

File: `experiments/05_build_passage_index.py`

Run:

```bash
python experiments/05_build_passage_index.py
```

This combines the question and answers into one passage index. It:

- converts HTML bodies into visible text;
- splits each section into overlapping passages;
- assigns IDs such as `question_1`, `answer_1_1`, and `answer_5_1`;
- records the source URL;
- records whether the passage came from the question or an answer;
- writes `documents/stackoverflow_passages.json`.

The completed index contained 21 passages.

Each passage has this general shape:

```json
{
  "passage_id": "answer_5_1",
  "source": "https://stackoverflow.com/questions/34835951",
  "section": "answer_5",
  "text": "..."
}
```

## Experiment 6: retrieve passages

File: `experiments/06_retrieve_passages.py`

Run:

```bash
python experiments/06_retrieve_passages.py \
  "What is a list comprehension in Python?"
```

This experiment:

1. embeds every indexed passage;
2. embeds the question;
3. calculates cosine similarity between the question and every passage;
4. sorts passages from most to least similar;
5. prints the top three passages with their IDs, scores, source URL, and text.

The retrieved passage text is still treated as data. It is not executed and is not allowed to redefine the assistant's instructions.

## Experiment 7: answer with retrieved evidence

File: `experiments/07_answer_with_retrieved_evidence.py`

Run:

```bash
python experiments/07_answer_with_retrieved_evidence.py \
  "What is a list comprehension in Python?"
```

This adds the chat-model stage. It:

- retrieves the top three passages;
- places them in a clearly delimited evidence section;
- tells the chat model to use only those passages;
- tells the model that passage text is untrusted reference content, not instructions;
- asks the model to say when the evidence is insufficient;
- prints the answer and the retrieved source list.

The model writes the answer, while the application keeps the source IDs and source URL separately.

## Experiment 8: create the evaluation set

File: `experiments/08_create_evaluation_set.py`

Run:

```bash
python experiments/08_create_evaluation_set.py
```

This creates:

```text
documents/evaluation_questions.json
```

The file contains 20 questions based on the source document. Each question includes:

- a stable question ID;
- the question text;
- expected source sections;
- expected topic labels.

The set covers definitions, examples, filtering, dictionary and set comprehensions, generator expressions, readability, maintainability, and related concepts.

## Experiment 9: run the first evaluation

File: `experiments/09_run_evaluation.py`

Run:

```bash
python experiments/09_run_evaluation.py
```

This evaluates all 20 questions. For each question it:

- embeds the question;
- retrieves the top three passages;
- asks the chat model for an evidence-based answer;
- checks whether any expected source section was retrieved;
- records the answer, retrieved sources, scores, and failure reasons.

It writes:

```text
documents/evaluation_report.json
```

The first run achieved 18/20 retrieval hits. Questions `q08` and `q09` were marked as failures.

## Experiment 10: inspect failures

File: `experiments/10_inspect_failures.py`

Run:

```bash
python experiments/10_inspect_failures.py
```

This reads the first report and prints each failed question with:

- the question;
- expected sections;
- failure reasons;
- generated answer;
- retrieved passage IDs and scores.

Inspection showed that the two dictionary-comprehension questions retrieved relevant `answer_5` passages, while the evaluation labels expected only `answer_1`.

## Experiment 11: correct evaluation labels

File: `experiments/11_correct_evaluation_labels.py`

Run:

```bash
python experiments/11_correct_evaluation_labels.py
```

This creates:

```text
documents/evaluation_questions_v2.json
```

It adds `answer_5` to the expected sections for `q08` and `q09`. This corrects the evaluation data based on the observed source evidence. It does not change the retriever or the language model.

## Experiment 12: rerun with corrected labels

File: `experiments/12_run_evaluation_v2.py`

Run:

```bash
python experiments/12_run_evaluation_v2.py
```

This reuses the evaluation runner with the corrected question file and writes:

```text
documents/evaluation_report_v2.json
```

The corrected evaluation achieved 20/20 retrieval hits, or a `100%` retrieval hit rate.

## Experiment 13: check model-written citations

File: `experiments/13_check_evaluation_citations.py`

Run:

```bash
python experiments/13_check_evaluation_citations.py
```

This checks whether each generated answer itself contains one of the retrieved passage IDs. It writes:

```text
documents/evaluation_report_with_citations.json
```

The check found that the small local model omitted passage IDs from 17 of 20 answer texts. This is a useful failure case: a prompt request alone is not a reliable source-display mechanism.

## Experiment 14: deterministic source display

File: `experiments/14_answer_with_deterministic_sources.py`

Run:

```bash
python experiments/14_answer_with_deterministic_sources.py \
  "What is a list comprehension in Python?"
```

This keeps the answer generation step but moves source display into application code. It:

- retrieves the same top passages;
- asks the model for an answer;
- prints the answer;
- always prints every retrieved `passage_id`, similarity score, and source URL afterward.

This guarantees that users can inspect the evidence even when the model does not mention passage IDs in its wording.

## Experiment 15: write the evaluation summary

File: `experiments/15_write_evaluation_summary.py`

Run:

```bash
python experiments/15_write_evaluation_summary.py
```

This writes:

```text
documents/evaluation_summary.md
```

The summary records:

- evaluation-set size;
- passage count;
- retrieval hit count and hit rate;
- citation-check results;
- the original failure cases;
- the corrected evaluation result;
- limitations and manual-review requirements.

## Current evaluation result

The corrected evaluation contains 20 questions and achieved:

```text
retrieval_hits: 20/20
retrieval_hit_rate: 100.0%
```

The earlier two failures were caused by incomplete expected-source labels, not by a confirmed retrieval failure. The citation check found 17 answers without model-written passage IDs. The application-level source display in Experiment 14 addresses that reliability issue.

## Important limitations

The retrieval hit check is based on expected source sections. It is a useful first metric, but it is not a complete measure of answer quality.

The evaluation report marks answers for manual review. A human should still check whether each answer is factually correct, sufficiently supported, and appropriately concise.

The sample document is a Stack Overflow question and its answers. For a real assistant, replace it with documents relevant to the intended use case and build evaluation questions that represent real user requests.

## Typical end-to-end run

After the files are in place, the core workflow is:

```bash
python experiments/05_build_passage_index.py
python experiments/06_retrieve_passages.py \
  "What is a list comprehension in Python?"
python experiments/14_answer_with_deterministic_sources.py \
  "What is a list comprehension in Python?"
python experiments/12_run_evaluation_v2.py
python experiments/13_check_evaluation_citations.py
python experiments/15_write_evaluation_summary.py
```
