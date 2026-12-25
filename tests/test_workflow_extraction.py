
from io import BytesIO

import pymupdf
from docx import Document

import pytest

from app.workflow.extraction import process_extraction


def create_test_pdf():
    pdf = pymupdf.open()
    page = pdf.new_page()
    page.insert_text(
        (72, 72),
        "Python Developer with Flask and SQL"
    )
    content = pdf.tobytes()
    pdf.close()
    return content


def create_test_docx():
    document = Document()
    document.add_paragraph(
        "Python Developer with Flask and SQL"
    )

    buffer = BytesIO()
    document.save(buffer)

    return buffer.getvalue()


def test_extracts_skills_from_pdf():
    result = process_extraction({
        "file_bytes": create_test_pdf(),
        "extension": ".pdf"
    })

    assert result["status"] == "extraction_completed"
    assert result["detected_skills"] == [
        "Python", "Flask", "SQL"
    ]
    assert "Python Developer" in result["extracted_text"]


def test_extracts_skills_from_docx():
    result = process_extraction({
        "file_bytes": create_test_docx(),
        "extension": ".docx"
    })

    assert result["status"] == "extraction_completed"
    assert result["detected_skills"] == [
        "Python", "Flask", "SQL"
    ]


def test_rejects_missing_file_content():
    with pytest.raises(ValueError, match="missing"):
        process_extraction({
            "file_bytes": b"",
            "extension": ".pdf"
        })


def test_rejects_unsupported_format():
    with pytest.raises(ValueError, match="Unsupported"):
        process_extraction({
            "file_bytes": b"sample",
            "extension": ".txt"
        })


def test_rejects_resume_without_selectable_text():
    pdf = pymupdf.open()
    pdf.new_page()
    content = pdf.tobytes()
    pdf.close()

    with pytest.raises(ValueError, match="No selectable text"):
        process_extraction({
            "file_bytes": content,
            "extension": ".pdf"
        })
