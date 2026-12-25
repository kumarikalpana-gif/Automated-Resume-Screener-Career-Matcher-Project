
def process_delivery(
    storage_result: dict,
    matching_result: dict
) -> dict:
    """
    Prepare the final resume matching result for delivery.
    """

    resume_id = storage_result.get("resume_id")

    if not isinstance(resume_id, int):
        raise ValueError("A valid resume ID is required.")

    if matching_result.get("status") != "matching_completed":
        raise ValueError("Matching has not been completed.")

    return {
        "status": "success",
        "message": "Resume screening workflow completed.",
        "resume_id": resume_id,
        "match_percentage": matching_result["match_percentage"],
        "matched_skills": matching_result["matched_skills"],
        "missing_skills": matching_result["missing_skills"],
        "workflow_status": "completed"
    }
