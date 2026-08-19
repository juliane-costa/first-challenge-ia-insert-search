from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import get_settings, get_vector_store


def ingest_pdf():
    settings = get_settings()
    pdf_path = Path(settings["pdf_path"])

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found at {pdf_path}")

    docs = PyPDFLoader(str(pdf_path)).load()
    splits = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        add_start_index=False,
    ).split_documents(docs)

    if not splits:
        print("No chunks produced from PDF; nothing to ingest.")
        return

    enriched = [
        Document(
            page_content=d.page_content,
            metadata={k: v for k, v in d.metadata.items() if v not in ("", None)},
        )
        for d in splits
    ]
    ids = [f"doc-{i}" for i in range(len(enriched))]

    store = get_vector_store()
    store.add_documents(documents=enriched, ids=ids)

    print(
        f"Ingested {len(enriched)} chunks from {pdf_path.name} "
        f"into collection '{settings['collection_name']}' "
        f"using {settings['provider']} / {settings['embedding_model']}."
    )


if __name__ == "__main__":
    ingest_pdf()
