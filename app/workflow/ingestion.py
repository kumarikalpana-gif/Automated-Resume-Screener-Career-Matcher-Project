
from pathlib import Path

from werkzeug.utils import secure_filename

from app.file_validator import (
    validate_resume_file,
    validate_file_content,
)


MAX_RESUME_SIZE = 5 * 1024 * 1024


def process_ingestion(filename: str, file_bytes: bytes) -> dict:
    """
    Validate an uploaded resume before extraction.

    Returns safe file metadata for the next workflow station.
    """

    if not filename or not filename.strip():
        raise ValueError("Filename is required.")

    if not file_bytes:
        raise ValueError("Uploaded file is empty.")

    if len(file_bytes) > MAX_RESUME_SIZE:
        raise ValueError("Resume exceeds the 5 MB size limit.")

    if not validate_resume_file(filename):
        raise ValueError("Only PDF and DOCX files are allowed.")

    if not validate_file_content(filename, file_bytes):
        raise ValueError("Uploaded file is invalid or corrupted.")

    safe_filename = secure_filename(filename)

    if not safe_filename:
        raise ValueError("Invalid filename.")

    extension = Path(safe_filename).suffix.lower()

    return {
        "filename": safe_filename,
        "extension": extension,
        "file_size": len(file_bytes),
        "file_bytes": file_bytes,
        "status": "ingestion_completed",
    }
