from app.resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx
)
from app.skill_extractor import extract_skills


def extract_document_text(ingestion_result: dict) -> str:
    file_bytes = ingestion_result.get("file_bytes")
    extension = ingestion_result.get("extension")

    if not file_bytes:
        raise ValueError("Document file content is missing.")

    if extension == ".pdf":
        extracted_text = extract_text_from_pdf(file_bytes)
    elif extension == ".docx":
        extracted_text = extract_text_from_docx(file_bytes)
    else:
        raise ValueError("Unsupported document format.")

    if not extracted_text:
        raise ValueError("No selectable text was found in the document.")

    return extracted_text


def process_extraction(ingestion_result: dict) -> dict:
    extracted_text = extract_document_text(ingestion_result)
    detected_skills = extract_skills(extracted_text)

    return {
        "extracted_text": extracted_text,
        "detected_skills": detected_skills,
        "status": "extraction_completed"
    }


def process_job_description_extraction(ingestion_result: dict) -> dict:
    extracted_text = extract_document_text(ingestion_result)
    extracted_skills = extract_skills(extracted_text)

    return {
        "extracted_text": extracted_text,
        "extracted_skills": extracted_skills,
        "status": "extraction_completed"
    }