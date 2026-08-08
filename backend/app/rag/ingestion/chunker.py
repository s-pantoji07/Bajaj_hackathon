
import json
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).resolve().parents[4]

TEXT_PATH = (
    BASE_DIR
    / "backend"
    / "app"
    / "rag"
    / "ingestion"
    / "output"
    / "factsheet.txt"
)

CHUNKS_PATH = (
    BASE_DIR
    / "backend"
    / "app"
    / "rag"
    / "ingestion"
    / "output"
    / "chunks.txt"
)

CHUNKS_JSON_PATH = (
    BASE_DIR
    / "backend"
    / "app"
    / "rag"
    / "ingestion"
    / "output"
    / "chunks.json"
)


def clean_text(text: str) -> str:
    """
    Clean common PDF extraction artifacts.
    """

    replacements = {
        "Â·": "•",
        "â€¢": "•",
        "Â": "",
        "\xa0": " ",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    text = text.replace("\r\n", "\n")

    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")

    return text.strip()


def split_pages(text: str) -> list[tuple[int, str]]:
    """
    Split extracted factsheet text into page-level sections.
    """

    pages = []

    sections = text.split("--- PAGE ")

    for section in sections:

        if not section.strip():
            continue

        lines = section.split("\n", 1)

        if len(lines) != 2:
            continue

        page_number_text, page_text = lines

        try:
            page_number = int(
                page_number_text.strip().rstrip("---")
            )
        except ValueError:
            continue

        pages.append(
            (
                page_number,
                page_text.strip(),
            )
        )

    return pages


def create_chunks(text: str) -> list[dict]:
    """
    Create semantic chunks while preserving page metadata.
    """

    pages = split_pages(text)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1800,
        chunk_overlap=250,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
        ],
    )

    chunks = []

    global_chunk_index = 1

    for page_number, page_text in pages:

        page_chunks = splitter.split_text(
            page_text
        )

        for page_chunk_index, chunk in enumerate(
            page_chunks,
            start=1,
        ):

            chunk = chunk.strip()

            if not chunk:
                continue

            chunks.append(
                {
                    "id": f"chunk_{global_chunk_index}",
                    "text": chunk,
                    "metadata": {
                        "source": "Factsheet_July-2026.pdf",
                        "page": str(page_number),
                        "fund": "Bajaj Finserv Mutual Fund",
                        "document_type": "mutual_fund_factsheet",
                        "page_chunk_index": str(
                            page_chunk_index
                        ),
                    },
                }
            )

            global_chunk_index += 1

    return chunks


def save_chunks(chunks: list[dict]) -> None:
    """
    Save both human-readable and structured chunk files.
    """

    CHUNKS_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # --------------------------------------------------
    # Human-readable TXT
    # --------------------------------------------------

    with open(
        CHUNKS_PATH,
        "w",
        encoding="utf-8",
    ) as file:

        for index, chunk in enumerate(
            chunks,
            start=1,
        ):

            file.write(
                f"--- CHUNK {index} ---\n\n"
            )

            metadata = chunk["metadata"]

            file.write(
                f"PAGE: {metadata['page']}\n"
            )

            file.write(
                f"FUND: {metadata['fund']}\n\n"
            )

            file.write(
                chunk["text"]
            )

            file.write("\n\n")

    # --------------------------------------------------
    # Structured JSON
    # --------------------------------------------------

    with open(
        CHUNKS_JSON_PATH,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            chunks,
            file,
            indent=2,
            ensure_ascii=False,
        )


def load_and_chunk() -> list[dict]:
    """
    Load extracted PDF text, clean it,
    create chunks and save them.
    """

    if not TEXT_PATH.exists():
        raise FileNotFoundError(
            f"Extracted text not found: {TEXT_PATH}"
        )

    with open(
        TEXT_PATH,
        "r",
        encoding="utf-8",
    ) as file:
        raw_text = file.read()

    cleaned_text = clean_text(
        raw_text
    )

    chunks = create_chunks(
        cleaned_text
    )

    save_chunks(
        chunks
    )

    print("=" * 60)
    print("Chunking completed")
    print("=" * 60)

    print(
        f"Original characters : {len(raw_text):,}"
    )

    print(
        f"Cleaned characters  : {len(cleaned_text):,}"
    )

    print(
        f"Chunks created      : {len(chunks)}"
    )

    print(
        f"TXT output          : {CHUNKS_PATH}"
    )

    print(
        f"JSON output         : {CHUNKS_JSON_PATH}"
    )

    print("=" * 60)

    return chunks


if __name__ == "__main__":
    load_and_chunk()

