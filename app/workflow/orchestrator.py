
from app.workflow.ingestion import process_ingestion
from app.workflow.extraction import process_extraction
from app.workflow.matching_station import process_matching
from app.workflow.storage_station import process_storage
from app.workflow.delivery_station import process_delivery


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
