# Task 04 — Interactive CLI chat (`src/chat.py`)

**Status:** Partial

## Goal

Provide a terminal chat loop that asks questions and prints RAG answers in the challenge format.

## Current state (checked)

| Item | Status |
|------|--------|
| Imports `search_prompt` | Done |
| Calls `search_prompt()` and handles failed init | Done (message only) |
| Interactive question loop | Missing (`pass`) |
| `PERGUNTA:` / `RESPOSTA:` printing | Missing |
| Exit commands (`sair` / `exit`) | Missing |

## Remaining steps

1. Keep init via `search_prompt()` from `search.py`
2. If init fails, keep the existing error message and exit
3. Loop while reading user input
4. For each question:
   - print `PERGUNTA: {question}`
   - call search/LLM
   - print `RESPOSTA: {answer}`
5. Exit cleanly on `sair`, `exit`, or empty input

## Expected CLI format

```
Faça sua pergunta:

PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: O faturamento foi de 10 milhões de reais.
```

## Acceptance

- [x] Script entrypoint and failed-init message exist
- [ ] Interactive loop works in the terminal
- [ ] Output matches `PERGUNTA:` / `RESPOSTA:` format
- [ ] User can quit the loop without crashing
