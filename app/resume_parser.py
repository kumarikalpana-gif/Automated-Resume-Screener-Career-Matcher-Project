
from io import BytesIO

import pymupdf
from docx import Document


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract selectable text from a PDF resume."""
    with pymupdf.open(stream=file_bytes, filetype="pdf") as pdf:
        pages = [page.get_text("text") for page in pdf]

    return "\n".join(pages).strip()


def extract_text_from_docx(file_bytes: bytes) -> str:
    """Extract text from paragraphs and tables in a DOCX resume."""
    document = Document(BytesIO(file_bytes))

    parts = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            parts.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            row_text = " | ".join(
                cell.text.strip() for cell in row.cells
            )
            if row_text.strip():
                parts.append(row_text)

    return "\n".join(parts).strip()
