
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from app.workflow.storage_station import process_storage


@pytest.fixture
def sample_data():
    ingestion_result = {
        "filename": "sample_resume.pdf",
        "extension": ".pdf",
        "file_bytes": b"sample PDF content",
    }

    extraction_result = {
        "detected_skills": ["Python", "Flask", "SQL"],
    }

    return ingestion_result, extraction_result


@patch("app.workflow.storage_station.save_resume_record")
@patch("app.workflow.storage_station.save_resume")
def test_stores_resume_successfully(
    mock_save_resume,
    mock_save_record,
    sample_data
):
    mock_save_resume.return_value = "resumes/test.pdf"
    mock_save_record.return_value = SimpleNamespace(id=10)

    ingestion, extraction = sample_data

    result = process_storage(ingestion, extraction)

    assert result["resume_id"] == 10
    assert result["storage_key"] == "resumes/test.pdf"
    assert result["status"] == "storage_completed"

    mock_save_resume.assert_called_once()
    mock_save_record.assert_called_once()


@patch("app.workflow.storage_station.delete_resume")
@patch("app.workflow.storage_station.save_resume_record")
@patch("app.workflow.storage_station.save_resume")
def test_deletes_file_when_database_save_fails(
    mock_save_resume,
    mock_save_record,
    mock_delete_resume,
    sample_data
):
    mock_save_resume.return_value = "resumes/test.pdf"
    mock_save_record.side_effect = Exception("Database failed")

    ingestion, extraction = sample_data

    with pytest.raises(Exception, match="Database failed"):
        process_storage(ingestion, extraction)

    mock_delete_resume.assert_called_once_with("resumes/test.pdf")


def test_rejects_missing_resume_information(sample_data):
    ingestion, extraction = sample_data
    ingestion["file_bytes"] = b""

    with pytest.raises(ValueError, match="missing"):
        process_storage(ingestion, extraction)


def test_rejects_invalid_detected_skills(sample_data):
    ingestion, extraction = sample_data
    extraction["detected_skills"] = "Python"

    with pytest.raises(ValueError, match="must be a list"):
        process_storage(ingestion, extraction)

