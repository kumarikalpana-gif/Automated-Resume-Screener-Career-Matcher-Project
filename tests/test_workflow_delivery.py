
import pytest

from app.workflow.delivery_station import process_delivery


def test_delivers_successful_matching_result():
    storage_result = {
        "resume_id": 10,
        "storage_key": "resumes/test.pdf",
        "status": "storage_completed"
    }

    matching_result = {
        "match_percentage": 75.0,
        "matched_skills": ["Python", "SQL"],
        "missing_skills": ["Docker"],
        "total_required_skills": 3,
        "status": "matching_completed"
    }

    result = process_delivery(storage_result, matching_result)

    assert result["status"] == "success"
    assert result["resume_id"] == 10
    assert result["match_percentage"] == 75.0
    assert result["matched_skills"] == ["Python", "SQL"]
    assert result["missing_skills"] == ["Docker"]
    assert result["workflow_status"] == "completed"

    assert "storage_key" not in result


def test_rejects_invalid_resume_id():
    with pytest.raises(ValueError, match="valid resume ID"):
        process_delivery(
            {"resume_id": "invalid"},
            {"status": "matching_completed"}
        )


def test_rejects_incomplete_matching():
    with pytest.raises(ValueError, match="not been completed"):
        process_delivery(
            {"resume_id": 10},
            {"status": "pending"}
        )
