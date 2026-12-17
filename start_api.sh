#!/bin/zsh

set -e

export LM_STUDIO_BASE_URL="${LM_STUDIO_BASE_URL:-http://192.168.0.101:8888/v1}"
export LM_STUDIO_CHAT_MODEL="${LM_STUDIO_CHAT_MODEL:-qwen2.5-1.5b-instruct-mlx}"
export LM_STUDIO_EMBEDDING_MODEL="${LM_STUDIO_EMBEDDING_MODEL:-text-embedding-nomic-embed-text-v1.5}"

exec python app/api_server.py