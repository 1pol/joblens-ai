import unicodedata
from pathlib import Path
import re
from docx import Document
from docx.table import Table
from pypdf import PdfReader


# PDF: read every page
def read_pdf(path: Path) -> str:
    pages = [page.extract_text() for page in PdfReader(path).pages]
    return "\n".join(pages)


# Word: read paragraphs and tables from top to bottom
def read_docx(path: Path) -> str:
    lines = []
    for block in Document(str(path)).iter_inner_content():
        if isinstance(block, Table):
            for row in block.rows:
                lines.append(" | ".join(cell.text for cell in row.cells))
        else:
            lines.append(block.text)
    return "\n".join(lines)


# Plain text: read the file directly
def read_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


# Which reader handles which file type
READERS = {".pdf": read_pdf, ".docx": read_docx, ".txt": read_txt}


def extract_text(path: Path) -> str:
    path = Path(path)
    reader = READERS.get(path.suffix.lower())

    if reader is None:
        raise ValueError("Unsupported file type. Use .pdf, .docx or .txt")

    text = reader(path).strip()

    if not text:
        raise ValueError("No text found. The file is empty or scanned")

    return unicodedata.normalize("NFKC", text)

EMAIL = r"[\w.+-]+@[\w-]+\.[\w.-]+"
PHONE = r"(?<!\d)\+?(?:\d[ ().-]{0,2}){10,13}(?!\d)"


# Remove contact details before the text goes to the LLM
def hide_contacts(text: str) -> str:
    text = re.sub(EMAIL, "[email]", text)
    return re.sub(PHONE, "[phone] ", text)

# Find the first email, on this laptop only
def find_email(text: str) -> str | None:
    match = re.search(EMAIL, text)
    return match.group() if match else None