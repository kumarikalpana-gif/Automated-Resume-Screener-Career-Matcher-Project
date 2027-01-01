
from app.workflow.ingestion import process_ingestion
from app.workflow.extraction import process_extraction
from app.workflow.matching_station import process_matching
from app.workflow.storage_station import process_storage
from app.workflow.delivery_station import process_delivery
from app.workflow.extraction import process_job_description_extraction

from app.workflow.extraction import process_job_description_extraction
from app.storage.storage_service import save_document, delete_document
from app.database.workflow_repository import save_workflow_records




def run_resume_workflow(
    filename: str,
    file_bytes: bytes,
    required_skills: list
) -> dict:
    """
    Execute all five resume screening workflow stations.
    """

    # Station 1: Ingestion
    ingestion_result = process_ingestion(
        filename,
        file_bytes
    )

    # Station 2: Extraction
    extraction_result = process_extraction(
        ingestion_result
    )

    # Station 3: Matching
    matching_result = process_matching(
        extraction_result["detected_skills"],
        required_skills
    )

    # Station 4: Validation and Storage
    storage_result = process_storage(
        ingestion_result,
        extraction_result
    )

    # Station 5: Delivery
    delivery_result = process_delivery(
        storage_result,
        matching_result
    )

    return delivery_result



def preview_job_description(
    filename: str,
    file_bytes: bytes
) -> dict:
    """
    Extract skills from a job description for recruiter review.
    """

    ingestion_result = process_ingestion(
        filename,
        file_bytes,
        document_type="job_description"
    )

    extraction_result = process_job_description_extraction(
        ingestion_result
    )

    return {
        "status": "success",
        "message": "Job description extracted successfully.",
        "extracted_skills": extraction_result["extracted_skills"],
        "workflow_status": "preview_completed"
    }



def run_two_document_workflow(
    job_description_filename: str,
    job_description_bytes: bytes,
    resume_filename: str,
    resume_bytes: bytes,
    job_title: str,
    company: str,
    required_skills: list
) -> dict:
    """Process a job description and resume, then save their match."""

    if not isinstance(job_title, str) or not job_title.strip():
        raise ValueError("Job title is required.")

    if not isinstance(company, str) or not company.strip():
        raise ValueError("Company name is required.")

    if not isinstance(required_skills, list):
        raise ValueError("Required skills must be a list.")

    # Station 1: Ingestion
    jd_ingestion = process_ingestion(
        job_description_filename,
        job_description_bytes,
        document_type="job_description"
    )

    resume_ingestion = process_ingestion(
        resume_filename,
        resume_bytes,
        document_type="resume"
    )

    # Station 2: Extraction
    jd_extraction = process_job_description_extraction(jd_ingestion)
    resume_extraction = process_extraction(resume_ingestion)

    # Station 3: Matching
    matching_result = process_matching(
        resume_extraction["detected_skills"],
        required_skills
    )

    # Station 4: File storage and database persistence
    jd_storage_key = None
    resume_storage_key = None

    try:
        jd_storage_key = save_document(
            jd_ingestion["file_bytes"],
            jd_ingestion["extension"],
            "job_description"
        )

        resume_storage_key = save_document(
            resume_ingestion["file_bytes"],
            resume_ingestion["extension"],
            "resume"
        )

        saved_records = save_workflow_records(
            job_data={
                "title": job_title.strip(),
                "company": company.strip(),
                "required_skills": required_skills,
                "filename": jd_ingestion["filename"],
                "file_type": jd_ingestion["extension"],
                "file_size": jd_ingestion["file_size"],
                "storage_key": jd_storage_key
            },
            resume_data={
                "filename": resume_ingestion["filename"],
                "file_type": resume_ingestion["extension"],
                "file_size": resume_ingestion["file_size"],
                "storage_key": resume_storage_key,
                "detected_skills": resume_extraction["detected_skills"]
            },
            matching_result=matching_result
        )

    except Exception:
        for storage_key, document_type in (
            (jd_storage_key, "job_description"),
            (resume_storage_key, "resume")
        ):
            if storage_key is not None:
                try:
                    delete_document(storage_key, document_type)
                except OSError:
                    pass

        raise

    # Station 5: Delivery
    return {
        "status": "success",
        "message": "Two-document screening workflow completed.",
        "job_id": saved_records["job_id"],
        "resume_id": saved_records["resume_id"],
        "match_result_id": saved_records["match_result_id"],
        "match_percentage": matching_result["match_percentage"],
        "matched_skills": matching_result["matched_skills"],
        "missing_skills": matching_result["missing_skills"],
        "detected_resume_skills": resume_extraction["detected_skills"],
        "workflow_status": "completed"
    }
