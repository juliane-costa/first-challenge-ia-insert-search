import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

SRC_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SRC_DIR.parent

load_dotenv(PROJECT_ROOT / ".env")

SUPPORTED_PROVIDERS = ("openai", "google")


def _require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Environment variable {name} is not set.")
    return value


def _normalize_database_url(url: str) -> str:
    """LangChain PGVector expects a SQLAlchemy URL with the psycopg driver."""
    if url.startswith("postgresql+psycopg://"):
        return url
    if url.startswith("postgresql://"):
        return "postgresql+psycopg://" + url.removeprefix("postgresql://")
    return url


def _resolve_pdf_path(raw_path: str) -> str:
    path = Path(raw_path)
    if path.is_absolute():
        return str(path)

    candidates = [
        Path.cwd() / path,
        SRC_DIR / path,
        PROJECT_ROOT / path,
    ]
    for candidate in candidates:
        if candidate.exists():
            return str(candidate.resolve())

    # Keep the original value so callers can surface a clear missing-file error later.
    return str((SRC_DIR / path).resolve())


def get_provider() -> str:
    provider = os.getenv("LLM_PROVIDER", "openai").strip().lower()
    if provider not in SUPPORTED_PROVIDERS:
        raise RuntimeError(
            f"Unsupported LLM_PROVIDER={provider!r}. "
            f"Use one of: {', '.join(SUPPORTED_PROVIDERS)}."
        )
    return provider


@lru_cache(maxsize=1)
def get_settings() -> dict:
    provider = get_provider()
    database_url = _normalize_database_url(_require_env("DATABASE_URL"))
    collection_name = _require_env("PG_VECTOR_COLLECTION_NAME")
    pdf_path = _resolve_pdf_path(_require_env("PDF_PATH"))

    if provider == "openai":
        _require_env("OPENAI_API_KEY")
        embedding_model = os.getenv(
            "OPENAI_EMBEDDING_MODEL",
            os.getenv("OPENAI_MODEL", "text-embedding-3-small"),
        )
        llm_model = os.getenv("OPENAI_LLM_MODEL", "gpt-5-nano")
    else:
        _require_env("GOOGLE_API_KEY")
        # Challenge docs mention models/embedding-001; current Gemini API exposes
        # models/gemini-embedding-001 as the working replacement.
        embedding_model = os.getenv(
            "GOOGLE_EMBEDDING_MODEL", "models/gemini-embedding-001"
        )
        llm_model = os.getenv("GOOGLE_LLM_MODEL", "gemini-2.5-flash-lite")

    return {
        "provider": provider,
        "database_url": database_url,
        "collection_name": collection_name,
        "pdf_path": pdf_path,
        "embedding_model": embedding_model,
        "llm_model": llm_model,
    }


def get_embeddings():
    settings = get_settings()
    if settings["provider"] == "openai":
        from langchain_openai import OpenAIEmbeddings

        return OpenAIEmbeddings(model=settings["embedding_model"])

    from langchain_google_genai import GoogleGenerativeAIEmbeddings

    return GoogleGenerativeAIEmbeddings(model=settings["embedding_model"])


def get_llm():
    settings = get_settings()
    if settings["provider"] == "openai":
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model=settings["llm_model"], temperature=0)

    from langchain_google_genai import ChatGoogleGenerativeAI

    return ChatGoogleGenerativeAI(model=settings["llm_model"], temperature=0)


def get_vector_store():
    from langchain_postgres import PGVector

    settings = get_settings()
    return PGVector(
        embeddings=get_embeddings(),
        collection_name=settings["collection_name"],
        connection=settings["database_url"],
        use_jsonb=True,
    )
