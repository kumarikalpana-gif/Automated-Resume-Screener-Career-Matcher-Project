from pathlib import Path
from uuid import uuid4


# Project root / instance / resumes
STORAGE_DIRECTORY = (
    Path(__file__).resolve().parents[2]
    / "instance"
    / "resumes"
)


def save_resume(file_bytes: bytes, extension: str) -> str:
    """
    Save a resume using a randomly generated filename.

    Returns the storage key, not the absolute file path.
    """
    if not file_bytes:
        raise ValueError("Cannot store an empty file.")

    if extension not in {".pdf", ".docx"}:
        raise ValueError("Unsupported file extension.")

    STORAGE_DIRECTORY.mkdir(parents=True, exist_ok=True)

    storage_filename = f"{uuid4().hex}{extension}"
    file_path = STORAGE_DIRECTORY / storage_filename

    file_path.write_bytes(file_bytes)

    return f"resumes/{storage_filename}"

def delete_resume(storage_key: str) -> None:
    """Delete a locally stored resume using its storage key."""

    prefix = "resumes/"

    if not storage_key.startswith(prefix):
        raise ValueError("Invalid storage key.")

    filename = storage_key[len(prefix):]

    if not filename or Path(filename).name != filename:
        raise ValueError("Invalid storage key.")

    file_path = STORAGE_DIRECTORY / filename
    file_path.unlink(missing_ok=True)