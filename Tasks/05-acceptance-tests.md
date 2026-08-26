# Task 05 — Acceptance / smoke tests

**Status:** Blocked (depends on tasks 00–04)

## Goal

Validate end-to-end behavior against the challenge examples.

## Current state (checked)

| Item | Status |
|------|--------|
| Ingestion runnable with real data | Not yet |
| Search/CLI returning answers | Not yet |
| Manual smoke tests executed | Not yet |

## Preconditions

- [x] Task 00 complete (env + Docker)
- [x] Task 01 complete (provider chosen)
- [x] Task 02 complete (PDF ingested)
- [x] Task 03 complete (search + LLM)
- [ ] Task 04 complete (CLI loop)

## Test cases

| # | Question | Expected |
|---|----------|----------|
| 1 | Qual o faturamento da Empresa SuperTechIABrazil? | Answer grounded in the PDF (e.g. 10 milhões de reais) |
| 2 | Quantos clientes temos em 2024? | `Não tenho informações necessárias para responder sua pergunta.` |
| 3 | Qual é a capital da França? | Same refusal phrase |
| 4 | Você acha isso bom ou ruim? | Same refusal phrase |

## How to run

1. Ensure Docker Postgres is up
2. Run ingestion: `python src/ingest.py`
3. Start chat: `python src/chat.py`
4. Ask the questions above

## Acceptance

- [ ] In-context question returns a PDF-based answer
- [ ] Out-of-context questions return the exact refusal phrase
- [ ] No hallucinated external knowledge in answers
