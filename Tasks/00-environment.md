# Task 00 — Environment setup

**Status:** Done

## Goal

Prepare local environment so ingestion and CLI search can run against PostgreSQL + pgVector.

## Current state (checked)

| Item | Status |
|------|--------|
| `.env` file exists | Done |
| `.env` ignored by git | Done |
| `OPENAI_API_KEY` / `GOOGLE_API_KEY` | Done (both set) |
| `DATABASE_URL` | Done |
| `PG_VECTOR_COLLECTION_NAME` | Done |
| `PDF_PATH` | Done (`./data/document.pdf`) |
| Embedding model vars | Done (`GOOGLE_EMBEDDING_MODEL` set) |
| `src/data/document.pdf` | Present |
| `docker compose up -d` | Done — `postgres_rag` healthy |
| `vector` extension in DB `rag` | Done |

## Notes

- `PDF_PATH=./data/document.pdf` resolves correctly when the working directory is `src/` (where the PDF lives under `data/`). If you run scripts from the project root, prefer `src/data/document.pdf` or `cd src` first.
- Bootstrap container may exit before the extension is visible; extension is confirmed installed (`vector` 0.8.2).

## Acceptance

- [x] `.env` exists and is not committed
- [x] API key filled in `.env`
- [x] `DATABASE_URL`, `PG_VECTOR_COLLECTION_NAME`, and `PDF_PATH` filled
- [x] Postgres container is healthy on port `5432`
- [x] `vector` extension is available in database `rag`
