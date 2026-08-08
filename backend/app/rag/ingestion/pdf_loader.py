from pathlib import Path

import fitz


BASE_DIR = Path(__file__).resolve().parents[4]

PDF_PATH = (
    BASE_DIR
    / "data"
    / "raw"
    / "Factsheet_July-2026.pdf"
)

OUTPUT_DIR = (
    BASE_DIR
    / "backend"
    / "app"
    / "rag"
    / "ingestion"
    / "output"
)

TEXT_PATH = OUTPUT_DIR / "factsheet.txt"


def extract_pdf_text() -> str:
    if not PDF_PATH.exists():
        raise FileNotFoundError(
            f"Factsheet not found: {PDF_PATH}"
        )

    document = fitz.open(PDF_PATH)

    pages = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text("text")

        if text.strip():
            pages.append(
                f"\n--- PAGE {page_number} ---\n\n{text}"
            )

    document.close()

    extracted_text = "\n".join(pages)

    return extracted_text


def save_extracted_text(text: str) -> None:
    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(
        TEXT_PATH,
        "w",
        encoding="utf-8",
    ) as file:
        file.write(text)


def load_factsheet() -> str:
    text = extract_pdf_text()
    save_extracted_text(text)

    print("=" * 60)
    print("PDF extraction completed")
    print("=" * 60)
    print(f"PDF       : {PDF_PATH}")
    print(f"Characters: {len(text):,}")
    print(f"Output    : {TEXT_PATH}")
    print("=" * 60)

    return text


if __name__ == "__main__":
    load_factsheet()