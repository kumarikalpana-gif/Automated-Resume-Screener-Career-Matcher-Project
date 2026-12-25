
from unittest.mock import patch

from app.workflow.orchestrator import run_resume_workflow


@patch("app.workflow.orchestrator.process_delivery")
@patch("app.workflow.orchestrator.process_storage")
@patch("app.workflow.orchestrator.process_matching")
@patch("app.workflow.orchestrator.process_extraction")
@patch("app.workflow.orchestrator.process_ingestion")
def test_runs_all_five_workflow_stations(
    mock_ingestion,
    mock_extraction,
    mock_matching,
    mock_storage,
    mock_delivery
):
    mock_ingestion.return_value = {
        "filename": "resume.pdf",
        "file_bytes": b"sample",
        "extension": ".pdf"
    }

    mock_extraction.return_value = {
        "detected_skills": ["Python", "SQL"]
    }

    mock_matching.return_value = {
        "match_percentage": 100.0,
        "matched_skills": ["Python", "SQL"],
        "missing_skills": [],
        "status": "matching_completed"
    }

    mock_storage.return_value = {
        "resume_id": 1,
        "status": "storage_completed"
    }

    expected_result = {
        "status": "success",
        "resume_id": 1,
        "match_percentage": 100.0,
        "workflow_status": "completed"
    }

    mock_delivery.return_value = expected_result

    result = run_resume_workflow(
        "resume.pdf",
        b"sample PDF content",
        ["Python", "SQL"]
    )

    assert result == expected_result

    mock_ingestion.assert_called_once()
    mock_extraction.assert_called_once_with(
        mock_ingestion.return_value
    )
    mock_matching.assert_called_once_with(
        ["Python", "SQL"],
        ["Python", "SQL"]
    )
    mock_storage.assert_called_once_with(
        mock_ingestion.return_value,
        mock_extraction.return_value
    )
    mock_delivery.assert_called_once_with(
        mock_storage.return_value,
        mock_matching.return_value
    )

