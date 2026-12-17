# Application Guide and Experiment Log

This file documents the Weeks 9–12 application work built on top of the completed Step 4 retrieval and evaluation project.

The project root is:

```text
/Users/anupam/ai-learning/step4-retrieval-evaluation
```

All commands below assume the Terminal is already in that directory.

---

## 1. Activate the existing environment

```bash
source .venv/bin/activate
```

---

## 2. Configure LM Studio

The application uses:

- Server: `http://192.168.0.101:8888/v1`
- Chat model: `qwen2.5-1.5b-instruct-mlx`
- Embedding model: `text-embedding-nomic-embed-text-v1.5`

Set the configuration for the current Terminal session:

```bash
export LM_STUDIO_BASE_URL="http://192.168.0.101:8888/v1"
export LM_STUDIO_CHAT_MODEL="qwen2.5-1.5b-instruct-mlx"
export LM_STUDIO_EMBEDDING_MODEL="text-embedding-nomic-embed-text-v1.5"
```

These variables must be set again when starting a new Terminal session.

---

## 3. Experiment 16: check LM Studio readiness

File:

```text
experiments/16_check_lm_studio_readiness.py
```

Purpose:

- checks whether the LM Studio server is reachable;
- lists the models visible to the server;
- verifies that the configured chat model exists;
- verifies that the configured embedding model exists.

Run:

```bash
python experiments/16_check_lm_studio_readiness.py
```

Observed result:

```text
readiness: ready
chat_model_status: found
embedding_model_status: found
```

---

## 4. Experiment 17: reject an empty question

File:

```text
experiments/17_check_empty_question.py
```

Purpose:

- checks for an empty question;
- prevents retrieval and model calls when no question is provided;
- returns a user-friendly message.

Run:

```bash
python experiments/17_check_empty_question.py ""
```

Observed result:

```text
status: rejected
reason: empty_question
message: Please enter a question about the indexed document.
```

---

## 5. Application configuration

File:

```text
app/config.py
```

Purpose:

- loads the LM Studio URL from `LM_STUDIO_BASE_URL`;
- loads the chat model from `LM_STUDIO_CHAT_MODEL`;
- loads the embedding model from `LM_STUDIO_EMBEDDING_MODEL`;
- keeps runtime configuration outside the application logic.

Run:

```bash
python app/config.py
```

Expected result:

```text
status: accepted
base_url: http://192.168.0.101:8888/v1
chat_model: qwen2.5-1.5b-instruct-mlx
embedding_model: text-embedding-nomic-embed-text-v1.5
```

---

## 6. Application health check

File:

```text
app/health_check.py
```

Purpose:

- uses the environment-based configuration;
- calls the LM Studio `/models` endpoint;
- verifies that both required models are available.

Run:

```bash
python app/health_check.py
```

Observed result:

```text
status: ready
available_model_count: 4
required_models: found
```

---

## 7. Application retrieval module

File:

```text
app/retrieval.py
```

Purpose:

- loads the source-tracked passage index;
- embeds the question;
- embeds the indexed passages;
- calculates cosine similarity;
- returns the top three passages;
- preserves passage IDs and source URLs.

Run:

```bash
python app/retrieval.py
```

Observed result included:

```text
retrieved_count: 3
rank: 1
passage_id: answer_5_1
similarity: 0.846084
source: https://stackoverflow.com/questions/34835951
```

---

## 8. Initial answer application

File:

```text
app/answer.py
```

Purpose:

- validates the question;
- retrieves the top passages;
- sends only the retrieved evidence to the chat model;
- tells the model that retrieved text is untrusted reference content;
- prints the answer;
- prints source IDs, similarity scores, and URLs separately.

Run:

```bash
python app/answer.py "What is a list comprehension in Python?"
```

The answer was generated successfully and source attribution was displayed separately.

---

## 9. Experiment: inspect an out-of-scope question

File:

```text
app/inspect_relevance.py
```

Purpose:

- measures retrieval scores without generating an answer;
- helps determine whether an input is likely related to the indexed document.

Run:

```bash
python app/inspect_relevance.py "What is the capital of France?"
```

Observed result:

```text
top_similarity: 0.390257
```

The retriever still returned passages even though the question was unrelated. This showed that retrieval alone cannot determine whether the document can answer a question.

---

## 10. Compare with an in-scope question

Run:

```bash
python app/inspect_relevance.py "What is a list comprehension in Python?"
```

Observed result:

```text
top_similarity: 0.846084
```

The initial score comparison was:

| Question type | Top similarity |
| ------------- | -------------: |
| In-scope      |       0.846084 |
| Out-of-scope  |       0.390257 |

---

## 11. Relevance baseline across the evaluation set

File:

```text
app/measure_relevance_baseline.py
```

Purpose:

- measures the top retrieval score for all 20 known evaluation questions;
- uses the completed Step 4 evaluation set;
- provides evidence before choosing a rejection threshold.

Run:

```bash
python app/measure_relevance_baseline.py
```

Observed range:

```text
lowest known in-scope score: 0.651361
highest known in-scope score: 0.846084
```

Based on this limited baseline, a provisional threshold of `0.60` was selected.

This threshold is not a universal guarantee. It must be reviewed with more real user questions.

---

## 12. Reject low-relevance questions

File:

```text
app/answer_with_scope_check.py
```

Purpose:

- rejects questions whose top similarity is below `0.60`;
- avoids generating an unsupported answer;
- displays the retrieval evidence for transparency.

Run:

```bash
python app/answer_with_scope_check.py "What is the capital of France?"
```

Observed result:

```text
scope_status: rejected
top_similarity: 0.390257
threshold: 0.60
```

Run an in-scope question:

```bash
python app/answer_with_scope_check.py "What is a list comprehension in Python?"
```

Observed result:

```text
scope_status: accepted
top_similarity: 0.846084
```

---

## 13. Detect unclear questions

File:

```text
app/question_clarity.py
```

Purpose:

- detects clearly incomplete questions;
- handles vague references such as “it”, “this”, or “that”;
- asks the user to provide a complete question before retrieval.

Run:

```bash
python app/question_clarity.py "What about it?"
```

Observed result:

```text
status: unclear
message: Please ask a complete question, such as "What is a list comprehension?"
```

---

## 14. Combined input review

File:

```text
app/answer_with_input_review.py
```

Purpose:

1. rejects empty questions;
2. rejects unclear questions;
3. retrieves passages for clear questions;
4. rejects low-relevance questions;
5. generates answers only when the question is clear and sufficiently relevant;
6. displays source attribution deterministically.

Test an unclear question:

```bash
python app/answer_with_input_review.py "What about it?"
```

Observed result:

```text
status: rejected
reason: unclear_question
```

Test an out-of-scope question:

```bash
python app/answer_with_input_review.py "What is the capital of France?"
```

Observed result:

```text
status: rejected
reason: out_of_scope_or_insufficient_evidence
top_similarity: 0.390257
threshold: 0.60
```

Test an in-scope question:

```bash
python app/answer_with_input_review.py "What is a list comprehension in Python?"
```

Observed result:

```text
status: answered
top_similarity: 0.846084
```

---

## 15. Stable application entry point

File:

```text
app/main.py
```

Purpose:

- provides one command for users to run the application;
- keeps the internal implementation details out of the normal usage command.

Run:

```bash
python app/main.py "What is a list comprehension in Python?"
```

The application should:

- print `status: answered`;
- print the generated answer;
- print the top similarity score;
- print the retrieved passage IDs;
- print the similarity scores;
- print the source URLs.

---

## 16. Current application structure

```text
step4-retrieval-evaluation/
├── APP_GUIDE.md
├── README.md
├── app/
│   ├── answer.py
│   ├── answer_with_input_review.py
│   ├── answer_with_scope_check.py
│   ├── config.py
│   ├── health_check.py
│   ├── inspect_relevance.py
│   ├── main.py
│   ├── measure_relevance_baseline.py
│   ├── question_clarity.py
│   ├── question_input.py
│   └── retrieval.py
├── documents/
│   ├── stackoverflow_passages.json
│   ├── evaluation_questions_v2.json
│   ├── evaluation_report_v2.json
│   └── evaluation_summary.md
└── experiments/
    ├── 01_embedding_smoke_test.py
    ├── ...
    ├── 15_write_evaluation_summary.py
    ├── 16_check_lm_studio_readiness.py
    └── 17_check_empty_question.py
```

---

## 17. Current safeguards

The application currently:

- treats retrieved passage text as untrusted reference content;
- ignores instructions contained inside retrieved passages;
- rejects empty questions;
- rejects clearly unclear questions;
- rejects questions with low retrieval relevance;
- displays source attribution outside the model-generated text;
- preserves passage IDs, similarity scores, and source URLs;
- keeps the original Step 4 evaluation files unchanged.

---

## 18. Current limitations

The project is not yet complete for Weeks 9–12.

Remaining work includes:

- add a simple web interface or HTTP API;
- test the application with another person;
- collect usability feedback;
- review answer factuality and wording;
- add more out-of-scope and unclear questions;
- validate or revise the provisional `0.60` threshold;
- record usability failures;
- improve answer formatting, including occasional wording issues such as missing spaces;
- update the main project documentation after the application structure stabilizes.

The current retrieval evaluation achieved a `20/20` retrieval hit rate, but that does not prove that every generated answer is factually correct. Human answer review is still required.

---

## 19. Local HTTP API

File:

```text
app/api_server.py
The API provides a simple local interface for sending questions as JSON.
Start the API server
Run this from the project root:
python app/api_server.py
Expected startup output:
server: http://127.0.0.1:8000
endpoints: GET /health, POST /ask
Keep this Terminal window running while testing the API.
Health endpoint
From a second Terminal window, run:
curl -sS "http://127.0.0.1:8000/health"
The health endpoint confirms that the local API process is running.
Ask a question
From a second Terminal window, run:
curl -sS -X POST "http://127.0.0.1:8000/ask" \
  -H "Content-Type: application/json" \
  --data '{"question":"What is a list comprehension in Python?"}'
The JSON response includes:
- status;
- the generated answer when accepted;
- top_similarity;
- the configured threshold when the question is rejected;
- retrieved passage_id values;
- similarity scores;
- source URLs.
Expected API behavior
An in-scope question returns an answered response with source attribution.

An unclear question returns a rejected response explaining that the question needs to be more specific.

An out-of-scope question returns a rejected response instead of asking the chat model to invent an answer.

The API currently binds to 127.0.0.1, so it is intended for local testing.
```

---

## 20. Production-readiness experiment: API latency

File:

```text
app/measure_latency.py
Purpose:
- measures how long one in-scope API request takes;
- records the HTTP status;
- records the application status;
- creates a baseline for future performance improvements.
Keep the API server running:
./start_api.sh
From a second Terminal, run:
python app/measure_latency.py
The output includes:
http_status: 200
application_status: answered
elapsed_ms: <measured value>
The elapsed_ms value depends on the local computer, network connection, LM Studio server, and model load state. It is a baseline measurement, not a fixed performance guarantee.
```

The cached API passed all six regression tests, so the optimization preserved behavior.

## Next, record this completed performance experiment in APP_GUIDE.md. Append:

## 21. Embedding-cache performance experiment

The original retrieval path embedded all 21 passages for every question.

Baseline retrieval timing:

```text
retrieval_ms: 1250.88
A reusable cache was created in:
documents/passage_embeddings.json
The cache contains:
- 21 passage embeddings;
- vector length 768;
- embedding model text-embedding-nomic-embed-text-v1.5.
Cached retrieval timing:
cached_retrieval_ms: 201.87
The cached retriever returned the same top passages and similarity scores as the original retriever.

The five-request API latency comparison was:
original_average_ms: 3404.71
cached_average_ms: 2233.38
This is an approximate reduction of 34% in average response time for the tested question.

The cached API also passed all six regression tests:
Ran 6 tests
OK
The cache must be rebuilt whenever the passage index changes or a different embedding model is selected.

After adding it, the next learning topic will be cache invalidation and index versioning.
```

---

## 22. Embedding-cache execution steps

### 22.1 Build the embedding cache

File: `app/build_embedding_cache.py`

Run from the project root:

    python app/build_embedding_cache.py

Expected output:

    output: documents/passage_embeddings.json
    passage_count: 21
    vector_length: 768
    embedding_model: text-embedding-nomic-embed-text-v1.5

This creates:

    documents/passage_embeddings.json

Rebuild the cache whenever:

- `documents/stackoverflow_passages.json` changes;
- the embedding model changes;
- the passage chunking logic changes.

### 22.2 Test cached retrieval

File: `app/retrieval_cached.py`

Run:

    python app/retrieval_cached.py "What is a list comprehension in Python?"

The result should show the same top passage IDs and similarity scores as the original retriever.

### 22.3 Measure cached retrieval latency

File: `app/measure_cached_retrieval_latency.py`

Run:

    python app/measure_cached_retrieval_latency.py

Observed result:

    retrieved_count: 3
    cached_retrieval_ms: 201.87

The earlier uncached retrieval measurement was:

    retrieval_ms: 1250.88

### 22.4 Test the cached answer service

File: `app/service_cached.py`

Run:

    python app/service_cached.py "What is a list comprehension in Python?"

The JSON response should include:

- `status`;
- `answer`;
- `top_similarity`;
- retrieved `passage_id` values;
- similarity scores;
- source URLs.

### 22.5 Start the cached API server

File: `app/api_server_cached.py`

Stop any existing API server with `Ctrl+C`, then run:

    python app/api_server_cached.py

Expected startup output:

    server: http://127.0.0.1:8000
    endpoints: GET /health, POST /ask

### 22.6 Test the cached API

From a second Terminal:

    curl -sS -X POST "http://127.0.0.1:8000/ask" \
      -H "Content-Type: application/json" \
      --data '{"question":"What is a list comprehension in Python?"}'

The response should contain:

    "status": "answered"

It should also include source attribution.

### 22.7 Measure cached API latency

File: `app/measure_cached_api_latency.py`

Run:

    python app/measure_cached_api_latency.py

Observed result:

    request_count: 5
    minimum_ms: 2125.13
    maximum_ms: 2446.72
    average_ms: 2233.38

The earlier uncached API average was:

    average_ms: 3404.71

### 22.8 Run regression tests against the cached API

Keep `app/api_server_cached.py` running.

From a second Terminal:

    python -m unittest discover -s tests -p "test_*.py" -v

Observed result:

    Ran 6 tests
    OK

This confirms that cached retrieval preserved:

- health-check behavior;
- successful in-scope answers;
- unclear-question rejection;
- out-of-scope rejection;
- invalid JSON rejection;
- missing-question rejection.

---

## 23. Answer-quality review

File:

    ANSWER_REVIEW.md

The answer-quality review checked:

- factual correctness;
- completeness;
- clarity;
- source support;
- overall usability.

The reviewed question was:

    What is a list comprehension in Python?

The reviewed answer:

- correctly explained list comprehensions;
- gave a valid squares example;
- compared a list comprehension with a regular `for` loop;
- included deterministic passage IDs;
- included similarity scores;
- included the source URL.

Training review result:

    Factual correctness: Pass
    Completeness: Pass
    Clarity: Pass
    Source support: Pass
    Overall result: Pass

The source attribution was displayed separately from the model-generated
answer. This keeps source display under application control instead of
depending on the language model to write citation IDs correctly.

This review is recorded as a training assumption that no outside-user issues
were found. In a real project, the result should be based on feedback from
another person who ran the project.

---

## 24. Weeks 9–12 completion status

For this training project, the Weeks 9–12 deliverable is considered complete
under the stated outside-user-review assumption.

The project now includes:

- a runnable command-line application;
- a local HTTP API;
- environment-based LM Studio configuration;
- a startup script;
- empty-question handling;
- unclear-question handling;
- out-of-scope rejection;
- evidence-grounded answers;
- deterministic source attribution;
- retrieval evaluation;
- API regression tests;
- invalid-request tests;
- embedding caching;
- cache freshness detection;
- latency measurements;
- answer-quality review instructions;
- setup and application documentation.

The original Step 4 evaluation remains available in the `documents/` directory.

The corrected retrieval evaluation achieved:

    retrieval_hits: 20/20
    retrieval_hit_rate: 100.0%

The API regression suite achieved:

    Ran 8 tests
    OK

The cache-freshness tests confirmed that:

- the current cache matches the passage index;
- changed passage content is detected;
- stale cache usage is rejected.

Known limitations remain:

- the relevance threshold of `0.60` is provisional;
- answer quality depends on the local chat model;
- the current API is intended for local use;
- the cache must be rebuilt when passage content or the embedding model changes;
- the outside-user review has been assumed for training purposes rather than
  independently verified.
