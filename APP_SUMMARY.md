# Application Summary

This file summarizes the Weeks 9–12 application work in execution order.

1. `experiments/16_check_lm_studio_readiness.py` — Confirms that LM Studio is reachable and both configured models are available.

2. `experiments/17_check_empty_question.py` — Rejects an empty question before retrieval or model generation.

3. `app/question_input.py` — Validates user input and accepts only non-empty questions.

4. `app/config.py` — Loads the LM Studio URL and model names from environment variables.

5. `app/health_check.py` — Confirms that the configured server exposes the required models.

6. `app/retrieval.py` — Embeds the question and passages, ranks passages by cosine similarity, and returns the top three sources.

7. `app/answer.py` — Generates an evidence-grounded answer and displays retrieved source attribution.

8. `app/inspect_relevance.py` — Measures retrieval similarity for individual questions without generating an answer.

9. `app/measure_relevance_baseline.py` — Measures top retrieval scores across the 20-question evaluation set.

10. `app/answer_with_scope_check.py` — Rejects questions whose top similarity is below the provisional `0.60` threshold.

11. `app/question_clarity.py` — Detects empty or vague questions such as “What about it?”

12. `app/answer_with_input_review.py` — Combines empty-input, unclear-question, and out-of-scope checks before answering.

13. `app/main.py` — Provides one stable command-line entry point for the assistant.

14. `app/service.py` — Returns structured JSON results for answers, rejections, scores, and sources.

15. `app/api_server.py` — Exposes the assistant through local `GET /health` and `POST /ask` endpoints.

16. `app/api_smoke_test.py` — Tests health, in-scope, unclear, and out-of-scope API behavior.

17. `tests/test_api_contract.py` — Automates the main API contract tests.

18. `tests/test_api_invalid_requests.py` — Verifies rejection of invalid JSON and missing-question requests.

19. `requirements.txt` — Records the observed dependency version `openai==3.71.0`.

20. `start_api.sh` — Starts the API with the required LM Studio configuration.

21. `app/measure_latency.py` — Measures the response time of one API request.

22. `app/measure_latency_batch.py` — Measures minimum, maximum, and average latency across five requests.

23. `app/measure_pipeline_stages.py` — Separately measures retrieval time and chat-generation time.

24. `app/build_embedding_cache.py` — Precomputes and stores embeddings for the 21 indexed passages.

25. `app/retrieval_cached.py` — Retrieves passages using cached passage embeddings instead of recomputing them.

26. `app/measure_cached_retrieval_latency.py` — Measures retrieval speed using the embedding cache.

27. `app/service_cached.py` — Generates structured answers using cached retrieval.

28. `app/api_server_cached.py` — Runs the local API using the cached retrieval service.

29. `app/measure_cached_api_latency.py` — Measures API latency after enabling cached retrieval.

30. `app/build_embedding_cache_with_fingerprint.py` — Stores a fingerprint of the passage index with the embedding cache.

31. `app/check_cache_freshness.py` — Checks whether the cache model, passage count, and passage fingerprint are current.

32. `app/retrieval_cached_v2.py` — Refuses to retrieve from a stale or mismatched cache.

33. `tests/test_stale_cache_detection.py` — Confirms that changed passage content is detected as stale.

34. `tests/test_cache_freshness.py` — Automates fresh-cache and stale-cache tests.

35. `ANSWER_REVIEW.md` — Provides a checklist for reviewing factual correctness, completeness, clarity, and source support.

36. `APP_GUIDE.md` — Documents setup, experiments, commands, API usage, evaluation, performance, caching, and limitations.

37. `USER_TEST_PLAN.md` — Provides a manual test plan for another person to run the project.

38. `APP_SUMMARY.md` — Provides this ordered one-line summary of the application work.

## Observed results

- LM Studio readiness: ready.
- Required models: found.
- Corrected retrieval evaluation: `20/20`.
- Original average API latency: `3404.71 ms`.
- Cached average API latency: `2233.38 ms`.
- Cached retrieval result: same top passages and similarity scores.
- API regression tests: `6 tests`, all passed.
- Cache-freshness tests: `2 tests`, all passed.
- Combined regression suite: `8 tests`, all passed.

## Current limitations

- The `0.60` relevance threshold is provisional.
- The local chat model can still produce wording issues.
- Answer quality requires human review.
- The API is currently intended for local use.
- The embedding cache must be rebuilt when the passage index or embedding model changes.
- Outside-user review is treated as successful for training purposes.
