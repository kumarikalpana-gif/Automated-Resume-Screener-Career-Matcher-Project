from pathlib import Path
from werkzeug.utils import secure_filename

from app.file_validator import validate_resume_file, validate_file_content

MAX_DOCUMENT_SIZE = 5 * 1024 * 1024


def process_ingestion(
    filename: str,
    file_bytes: bytes,
    document_type: str = "resume"
) -> dict:

    if document_type not in ("resume", "job_description"):
        raise ValueError("Unsupported document type.")

    if not filename or not filename.strip():
        raise ValueError("Filename is required.")

    if not file_bytes:
        raise ValueError("Uploaded file is empty.")

    if len(file_bytes) > MAX_DOCUMENT_SIZE:
        raise ValueError("Document exceeds the 5 MB size limit.")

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
        "document_type": document_type,
        "status": "ingestion_completed"
    }