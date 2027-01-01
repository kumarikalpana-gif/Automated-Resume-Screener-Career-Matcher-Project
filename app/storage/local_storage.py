
from pathlib import Path
from uuid import uuid4


INSTANCE_DIRECTORY = (
    Path(__file__).resolve().parents[2] / "instance"
)

ALLOWED_EXTENSIONS = {".pdf", ".docx"}

STORAGE_DIRECTORY = INSTANCE_DIRECTORY / "resumes"

STORAGE_DIRECTORIES = {
    "resume": STORAGE_DIRECTORY,
    "job_description": INSTANCE_DIRECTORY / "job_descriptions",
}


def save_document(
    file_bytes: bytes,
    extension: str,
    document_type: str
) -> str:
    """Save a document and return its relative storage key."""

    if document_type not in STORAGE_DIRECTORIES:
        raise ValueError("Unsupported document type.")

    if not file_bytes:
        raise ValueError("Cannot store an empty file.")

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported file extension.")

    storage_directory = (
        STORAGE_DIRECTORY
        if document_type == "resume"
        else STORAGE_DIRECTORIES[document_type]
    )
    storage_directory.mkdir(parents=True, exist_ok=True)

    storage_filename = f"{uuid4().hex}{extension}"
    file_path = storage_directory / storage_filename

    file_path.write_bytes(file_bytes)

    folder_name = (
        "resumes"
        if document_type == "resume"
        else "job_descriptions"
    )

    return f"{folder_name}/{storage_filename}"


def delete_document(storage_key: str, document_type: str) -> None:
    """Delete a document after validating its storage key."""

    if document_type not in STORAGE_DIRECTORIES:
        raise ValueError("Unsupported document type.")

    folder_name = (
        "resumes"
        if document_type == "resume"
        else "job_descriptions"
    )
    prefix = f"{folder_name}/"

    if not isinstance(storage_key, str) or not storage_key.startswith(prefix):
        raise ValueError("Invalid storage key.")

    filename = storage_key[len(prefix):]

    if (
        not filename
        or Path(filename).name != filename
        or "/" in filename
        or "\\" in filename
    ):
        raise ValueError("Invalid storage key.")

    storage_directory = (
        STORAGE_DIRECTORY
        if document_type == "resume"
        else STORAGE_DIRECTORIES[document_type]
    )

    file_path = storage_directory / filename
    file_path.unlink(missing_ok=True)


def save_resume(file_bytes: bytes, extension: str) -> str:
    """Backward-compatible resume storage function."""

    return save_document(file_bytes, extension, "resume")


def delete_resume(storage_key: str) -> None:
    """Backward-compatible resume deletion function."""

    delete_document(storage_key, "resume")
