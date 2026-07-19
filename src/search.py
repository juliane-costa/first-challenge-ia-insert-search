from pathlib import Path

PROMPT_PATH = Path(__file__).parent / "prompts" / "rag_prompt.txt"
PROMPT_TEMPLATE = PROMPT_PATH.read_text(encoding="utf-8")

def search_prompt(question=None):
    pass