import pytest
from pypdf import PdfWriter

from app.services.resume_text import extract_text


def test_pdf_without_text_is_rejected(tmp_path):
    pdf_path = tmp_path / "blank.pdf"
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    writer.write(pdf_path)

    with pytest.raises(ValueError, match="No text found"):
        extract_text(pdf_path)