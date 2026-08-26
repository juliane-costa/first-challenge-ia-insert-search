# Task 01 — Shared provider config

**Status:** Done

## Goal

Centralize env loading and choose one LLM/embedding provider used consistently by ingest and search.

## Current state (checked)

| Item | Status |
|------|--------|
| Shared module `src/config.py` | Done |
| Env loading (`DATABASE_URL`, collection, PDF, keys, models) | Done |
| Provider choice via `LLM_PROVIDER` | Done (`openai` \| `google`) |
| `get_embeddings()` / `get_llm()` / `get_vector_store()` | Done |
| `ingest.py` / `search.py` import shared settings | Done |

## Provider options

| Provider | Env value | Embeddings | LLM |
|----------|-----------|------------|-----|
| OpenAI | `LLM_PROVIDER=openai` | `text-embedding-3-small` | `gpt-5-nano` |
| Gemini | `LLM_PROVIDER=google` | `models/embedding-001` | `gemini-2.5-flash-lite` |

## How to use

```python
from config import get_settings, get_embeddings, get_llm, get_vector_store

settings = get_settings()
embeddings = get_embeddings()
llm = get_llm()
store = get_vector_store()
```

Switch provider in `.env`:

```env
LLM_PROVIDER=openai
# or
LLM_PROVIDER=google
```

## Acceptance

- [x] Same embedding model is used in ingestion and search
- [x] Secrets come only from environment variables
- [x] Collection name matches across ingest and search
- [x] LLM model is configured for the chosen provider
