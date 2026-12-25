
from app.resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx,
)

from app.skill_extractor import extract_skills


def process_extraction(ingestion_result: dict) -> dict:
    """
    Extract resume text and identify skills.
    """

    file_bytes = ingestion_result.get("file_bytes")
    extension = ingestion_result.get("extension")

    if not file_bytes:
        raise ValueError("Resume file content is missing.")

    if extension == ".pdf":
        extracted_text = extract_text_from_pdf(file_bytes)

    elif extension == ".docx":
        extracted_text = extract_text_from_docx(file_bytes)

    else:
        raise ValueError("Unsupported resume format.")

    if not extracted_text:
        raise ValueError("No selectable text was found in the resume.")

    detected_skills = extract_skills(extracted_text)

    return {
        "extracted_text": extracted_text,
        "detected_skills": detected_skills,
        "status": "extraction_completed",
    }
