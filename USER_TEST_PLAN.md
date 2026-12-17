# Document QA Assistant: User Test Plan

## Goal

Ask another person to use the local API and report whether:

- setup instructions are understandable;
- the assistant answers a relevant question;
- unclear questions receive useful guidance;
- unrelated questions are rejected safely;
- source attribution is understandable.

## Tester setup

From the project root:

```bash
source .venv/bin/activate

export LM_STUDIO_BASE_URL="http://192.168.0.101:8888/v1"
export LM_STUDIO_CHAT_MODEL="qwen2.5-1.5b-instruct-mlx"
export LM_STUDIO_EMBEDDING_MODEL="text-embedding-nomic-embed-text-v1.5"

python app/api_server.py
```
