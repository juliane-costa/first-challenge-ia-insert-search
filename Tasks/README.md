# Tasks overview — Ingestão e Busca Semântica

Implementation checklist derived from `challenge_description.md`.

**Last checked:** 2026-08-11

## Status summary

| Task | Status | Notes |
|------|--------|-------|
| [00-environment](./00-environment.md) | Done | `.env` filled; `postgres_rag` healthy; `vector` extension OK |
| [01-shared-config](./01-shared-config.md) | Done | `src/config.py` with provider, embeddings, LLM, PGVector helpers |
| [02-ingest-pdf](./02-ingest-pdf.md) | Done | 67 chunks ingested into `faturamento_empresas` (OpenAI) |
| [03-search-rag](./03-search-rag.md) | Done | k=10 retrieval + RAG prompt + LLM; smoke tests OK |
| [04-cli-chat](./04-cli-chat.md) | Partial | Skeleton + init error message; chat loop is `pass` |
| [05-acceptance-tests](./05-acceptance-tests.md) | Blocked | Depends on tasks 02–04 |

## Already provided by the repo (scaffold)

- [x] Project layout (`src/`, `docker-compose.yml`, `requirements.txt`)
- [x] PDF at `src/data/document.pdf`
- [x] RAG prompt template at `src/prompts/rag_prompt.txt`
- [x] Stub entrypoints: `src/ingest.py`, `src/search.py`, `src/chat.py`
- [x] `.env.example` and `.gitignore` (includes `.env`)
- [x] Local env + Docker/pgVector (task 00)
- [x] Shared provider config (task 01)

## What you still must implement

1. Implement interactive CLI loop (task 04)
2. Run smoke tests (task 05)

## Order

1. [00-environment.md](./00-environment.md) — `.env` + Docker/pgVector
2. [01-shared-config.md](./01-shared-config.md) — provider + shared settings
3. [02-ingest-pdf.md](./02-ingest-pdf.md) — PDF → chunks → embeddings → PGVector
4. [03-search-rag.md](./03-search-rag.md) — similarity search + mandatory prompt + LLM
5. [04-cli-chat.md](./04-cli-chat.md) — interactive terminal chat
6. [05-acceptance-tests.md](./05-acceptance-tests.md) — smoke tests for in/out of context

## Stack (mandatory)

- Python + LangChain
- PostgreSQL + pgVector via repo `docker-compose.yml`
- Secrets only in environment variables

## Deliverables

| File | Responsibility | Implementation status |
|------|----------------|------------------------|
| `src/config.py` | Shared env/provider helpers | Done |
| `src/ingest.py` | Ingestion pipeline | Done |
| `src/search.py` | Retrieval + RAG prompt + LLM call | Done |
| `src/chat.py` | CLI loop | Stub only |
| `src/prompts/rag_prompt.txt` | Prompt template (do not alter refusal rules) | Done |
