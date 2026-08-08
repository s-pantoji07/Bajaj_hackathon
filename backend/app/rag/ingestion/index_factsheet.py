
import json
from pathlib import Path

from app.rag.vector_store.chroma_store import ChromaStore


BASE_DIR = Path(__file__).resolve().parents[4]

CHUNKS_JSON_PATH = (
    BASE_DIR
    / "backend"
    / "app"
    / "rag"
    / "ingestion"
    / "output"
    / "chunks.json"
)


def index_factsheet():
    """
    Load structured chunks and index them into ChromaDB.
    """

    if not CHUNKS_JSON_PATH.exists():
        raise FileNotFoundError(
            f"Chunks JSON not found: {CHUNKS_JSON_PATH}"
        )

    # --------------------------------------------------
    # Load chunks
    # --------------------------------------------------

    with open(
        CHUNKS_JSON_PATH,
        "r",
        encoding="utf-8",
    ) as file:

        chunks = json.load(file)

    if not chunks:
        raise ValueError(
            "No chunks found in chunks.json"
        )

    print(
        f"Chunks loaded from JSON: {len(chunks)}"
    )

    # --------------------------------------------------
    # Initialize ChromaDB
    # --------------------------------------------------

    store = ChromaStore()

    existing_count = store.count()

    if existing_count > 0:

        print(
            f"ChromaDB already contains "
            f"{existing_count} documents."
        )

        print(
            "Skipping indexing to avoid duplicates."
        )

        return

    # --------------------------------------------------
    # Prepare ChromaDB data
    # --------------------------------------------------

    documents = [
        chunk["text"]
        for chunk in chunks
    ]

    metadatas = [
        {
            "source": str(
                chunk["metadata"].get(
                    "source",
                    "Factsheet_July-2026.pdf",
                )
            ),
            "page": str(
                chunk["metadata"].get(
                    "page",
                    "unknown",
                )
            ),
            "fund": str(
                chunk["metadata"].get(
                    "fund",
                    "Bajaj Finserv Mutual Fund",
                )
            ),
            "document_type": str(
                chunk["metadata"].get(
                    "document_type",
                    "mutual_fund_factsheet",
                )
            ),
            "page_chunk_index": str(
                chunk["metadata"].get(
                    "page_chunk_index",
                    "unknown",
                )
            ),
        }
        for chunk in chunks
    ]

    ids = [
        str(chunk["id"])
        for chunk in chunks
    ]

    # --------------------------------------------------
    # Index into ChromaDB
    # --------------------------------------------------

    store.add_documents(
        documents=documents,
        metadatas=metadatas,
        ids=ids,
    )

    # --------------------------------------------------
    # Verify
    # --------------------------------------------------

    final_count = store.count()

    print("=" * 60)
    print("Factsheet indexed successfully")
    print("=" * 60)

    print(
        f"Chunks indexed : {len(chunks)}"
    )

    print(
        f"ChromaDB count : {final_count}"
    )

    print("=" * 60)


if __name__ == "__main__":
    index_factsheet()

