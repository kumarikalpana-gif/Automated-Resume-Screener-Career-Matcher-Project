
from pathlib import Path
from io import BytesIO

import pymupdf
from docx import Document


ALLOWED_EXTENSIONS = {".pdf", ".docx"}


def validate_resume_file(filename: str) -> bool:
    if not filename or not filename.strip():
        return False

    extension = Path(filename).suffix.lower()
    return extension in ALLOWED_EXTENSIONS


def validate_file_content(filename: str, file_bytes: bytes) -> bool:
    """
    Check whether uploaded bytes represent a readable PDF or DOCX.
    """
    if not file_bytes:
        return False

    extension = Path(filename).suffix.lower()

    try:
        if extension == ".pdf":
            with pymupdf.open(
                stream=file_bytes,
                filetype="pdf"
            ) as document:
                return len(document) > 0

        if extension == ".docx":
            Document(BytesIO(file_bytes))
            return True

    except Exception:
        return False

    return False
