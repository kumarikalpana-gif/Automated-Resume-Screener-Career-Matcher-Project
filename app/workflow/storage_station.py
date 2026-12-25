
from app.storage.local_storage import save_resume, delete_resume

from app.database.resume_repository import save_resume_record


def process_storage(ingestion_result: dict, extraction_result: dict) -> dict:
    """
    Store the resume file and its metadata.
    """

    filename = ingestion_result.get("filename")
    extension = ingestion_result.get("extension")
    file_bytes = ingestion_result.get("file_bytes")
    detected_skills = extraction_result.get("detected_skills")

    if not filename or not file_bytes or not extension:
        raise ValueError("Required resume information is missing.")

    if not isinstance(detected_skills, list):
        raise ValueError("Detected skills must be a list.")

    storage_key = None

    try:
        storage_key = save_resume(file_bytes, extension)

        saved_resume = save_resume_record(
            original_filename=filename,
            file_type=extension,
            file_size=len(file_bytes),
            storage_key=storage_key,
            detected_skills=detected_skills
        )

        return {
            "resume_id": saved_resume.id,
            "storage_key": storage_key,
            "status": "storage_completed"
        }

    except Exception:
        if storage_key is not None:
            try:
                delete_resume(storage_key)
            except Exception:
                pass

        raise
