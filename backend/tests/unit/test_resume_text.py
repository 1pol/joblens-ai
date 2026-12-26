import pytest
from docx import Document
from pypdf import PdfWriter

from app.services.resume_text import extract_text, hide_contacts

def test_pdf_without_text_is_rejected(tmp_path):
    pdf_path = tmp_path / "blank.pdf"
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    writer.write(pdf_path)

    with pytest.raises(ValueError, match="No text found"):
        extract_text(pdf_path)

def test_docx_reads_paragraphs_and_tables(tmp_path):
    docx_path = tmp_path / "resume.docx"
    document = Document()
    document.add_paragraph("Skills: Python")
    table = document.add_table(rows=1, cols=2)
    table.cell(0, 0).text = "B.Tech"
    table.cell(0, 1).text = "2027"
    document.save(str(docx_path))

    assert extract_text(docx_path) == "Skills: Python\nB.Tech | 2027"


def test_txt_is_read(tmp_path):
    txt_path = tmp_path / "resume.txt"
    txt_path.write_text("Skills: Python", encoding="utf-8")

    assert extract_text(txt_path) == "Skills: Python"


def test_unknown_file_type_is_rejected(tmp_path):
    with pytest.raises(ValueError, match="Unsupported file type"):
        extract_text(tmp_path / "resume.exe")

def test_email_and_phone_are_hidden():
    text = "ravi@example.com | +91 99870 11206 | Python"

    safe_text = hide_contacts(text)

    assert "ravi@example.com" not in safe_text
    assert "99870" not in safe_text
    assert "Python" in safe_text


def test_years_and_marks_are_not_hidden():
    text = "Class XII 78.8% | 2019 - 2023 | 50,000 records"

    assert hide_contacts(text) == text