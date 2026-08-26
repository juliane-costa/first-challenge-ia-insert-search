# Task 02 — PDF ingestion (`src/ingest.py`)

**Status:** Done

## Goal

Read the PDF, chunk it, generate embeddings, and store vectors in PostgreSQL with pgVector.

## Current state (checked)

| Item | Status |
|------|--------|
| `ingest_pdf()` implementation | Done |
| `PyPDFLoader` usage | Done |
| Chunking (1000 / overlap 150) | Done (34 pages → 67 chunks) |
| Embeddings + `PGVector` persist | Done |

## Verified run

```text
Ingested 67 chunks from document.pdf into collection 'faturamento_empresas'
using openai / text-embedding-3-small.
```

## How to run

```bash
source .venv/bin/activate
cd src
python ingest.py
```

## Acceptance

- [x] PDF is loaded and split with the required chunk/overlap sizes
- [x] Embeddings are stored in the configured collection
- [x] Script completes without errors against the Docker Postgres instance
