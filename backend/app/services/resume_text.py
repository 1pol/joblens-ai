import unicodedata
from pathlib import Path

from pypdf import PdfReader


def extract_text(path: Path) -> str:
    reader = PdfReader(path)
    pages = [page.extract_text() for page in reader.pages]
    text = "\n".join(pages).strip()

    if not text:
        raise ValueError("No text found. This looks like a scanned PDF")

    return unicodedata.normalize("NFKC", text)