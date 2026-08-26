# Task 03 — Semantic search + RAG prompt (`src/search.py`)

**Status:** Done

## Goal

Given a user question, retrieve the top-10 similar chunks, build the mandatory RAG prompt, and call the LLM.

## Current state (checked)

| Item | Status |
|------|--------|
| Loads `src/prompts/rag_prompt.txt` into `PROMPT_TEMPLATE` | Done |
| `search_prompt()` implementation | Done |
| `PGVector` connection / retrieval | Done |
| `similarity_search_with_score(..., k=10)` | Done |
| Prompt fill (`{contexto}`, `{pergunta}`) | Done |
| LLM call | Done |

## Behavior

- `search_prompt()` → returns callable `ask(question) -> str` for the CLI
- `search_prompt(question)` → answers immediately
- Uses shared `get_vector_store()` + `get_llm()` from `config.py`

## Verified run

```text
Q: Qual o faturamento da Empresa SuperTechIABrazil?
A: R$ 10.000.000,00

Q: Quantos clientes temos em 2024?
A: Não tenho informações necessárias para responder sua pergunta.
```

## Acceptance

- [x] Prompt template file exists and is loaded
- [x] Retrieval uses `k=10`
- [x] Prompt template placeholders are filled and sent to the LLM
- [x] Refusal phrase is unchanged
- [x] `search_prompt()` returns something usable by the CLI
