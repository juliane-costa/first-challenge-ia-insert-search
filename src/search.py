from pathlib import Path

from config import get_llm, get_vector_store

PROMPT_PATH = Path(__file__).parent / "prompts" / "rag_prompt.txt"
PROMPT_TEMPLATE = PROMPT_PATH.read_text(encoding="utf-8")


def _build_context(results) -> str:
    return "\n\n".join(doc.page_content.strip() for doc, _score in results if doc.page_content)


def _answer_question(store, llm, question: str) -> str:
    results = store.similarity_search_with_score(question, k=10)
    contexto = _build_context(results)
    prompt = PROMPT_TEMPLATE.format(contexto=contexto, pergunta=question)
    response = llm.invoke(prompt)
    content = getattr(response, "content", None)
    if isinstance(content, list):
        # Some providers return multimodal-style content blocks.
        parts = []
        for block in content:
            if isinstance(block, dict) and "text" in block:
                parts.append(block["text"])
            else:
                parts.append(str(block))
        return "".join(parts).strip()
    if content is not None:
        return str(content).strip()
    return str(response).strip()


def search_prompt(question=None):
    """Return a callable that answers questions, or answer immediately if question is given.

    chat.py initializes with ``chain = search_prompt()`` and later calls ``chain(question)``.
    """
    try:
        store = get_vector_store()
        llm = get_llm()
    except Exception as exc:
        print(f"Erro ao inicializar busca/LLM: {exc}")
        return None

    def ask(user_question: str) -> str:
        return _answer_question(store, llm, user_question)

    if question is not None:
        return ask(question)

    return ask
