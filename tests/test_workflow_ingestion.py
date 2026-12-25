
from app.workflow.ingestion import process_ingestion

import pymupdf
import pytest


def create_test_pdf():
    pdf = pymupdf.open()
    page = pdf.new_page()
    page.insert_text((72, 72), "Python Developer Resume")
    content = pdf.tobytes()
    pdf.close()
    return content


def test_accepts_valid_pdf():
    result = process_ingestion(
        "resume.pdf",
        create_test_pdf()
    )

    assert result["filename"] == "resume.pdf"
    assert result["extension"] == ".pdf"
    assert result["status"] == "ingestion_completed"
    assert result["file_size"] > 0


def test_rejects_empty_file():
    with pytest.raises(ValueError, match="empty"):
        process_ingestion("resume.pdf", b"")


def test_rejects_unsupported_file():
    with pytest.raises(ValueError, match="PDF and DOCX"):
        process_ingestion("resume.txt", b"sample content")


def test_rejects_corrupted_pdf():
    with pytest.raises(ValueError, match="invalid or corrupted"):
        process_ingestion("resume.pdf", b"invalid PDF")


def test_rejects_oversized_file():
    oversized_content = b"A" * (5 * 1024 * 1024 + 1)

    with pytest.raises(ValueError, match="5 MB"):
        process_ingestion("resume.pdf", oversized_content)
