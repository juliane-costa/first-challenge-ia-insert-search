from pathlib import Path

from config import get_settings

PROMPT_PATH = Path(__file__).parent / "prompts" / "rag_prompt.txt"
PROMPT_TEMPLATE = PROMPT_PATH.read_text(encoding="utf-8")


def search_prompt(question=None):
    settings = get_settings()
    # Task 03 will retrieve context and call the shared LLM using these settings.
    _ = settings
    return None