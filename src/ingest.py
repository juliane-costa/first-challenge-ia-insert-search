from config import get_settings


def ingest_pdf():
    settings = get_settings()
    # Task 02 will load/split/embed using these shared settings.
    _ = settings


if __name__ == "__main__":
    ingest_pdf()
