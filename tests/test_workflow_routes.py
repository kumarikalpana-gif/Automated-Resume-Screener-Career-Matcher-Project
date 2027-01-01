
from io import BytesIO
from unittest.mock import patch

from app import create_app
from app.config import TestingConfig

def test_workflow_endpoint_success():
    app = create_app(TestingConfig)
    client = app.test_client()

    expected_result = {
        "status": "success",
        "job_id": 1,
        "resume_id": 1,
        "match_result_id": 1,
        "match_percentage": 75.0,
        "matched_skills": ["Python", "SQL"],
        "missing_skills": [],
        "detected_resume_skills": ["Python", "SQL"],
        "workflow_status": "completed"
    }

    with patch(
        "app.routes.run_two_document_workflow",
        return_value=expected_result
    ) as mock_workflow:

        response = client.post(
            "/api/v1/workflow/run",
            data={
                "job_description": (
                    BytesIO(b"sample JD PDF content"),
                    "job_description.pdf"
                ),
                "resume": (
                    BytesIO(b"sample resume PDF content"),
                    "resume.pdf"
                ),
                "job_title": "Python Developer",
                "company": "Demo Company",
                "required_skills": '["Python", "SQL"]'
            },
            content_type="multipart/form-data"
        )

    assert response.status_code == 201
    assert response.json == expected_result
    mock_workflow.assert_called_once()

def test_workflow_rejects_missing_resume():
    app = create_app(TestingConfig)
    client = app.test_client()

    response = client.post(
        "/api/v1/workflow/run",
        data={
            "required_skills": '["Python"]'
        }
    )

    assert response.status_code == 400


def test_workflow_rejects_invalid_json():
    app = create_app(TestingConfig)
    client = app.test_client()

    response = client.post(
        "/api/v1/workflow/run",
        data={
            "resume": (
                BytesIO(b"sample"),
                "resume.pdf"
            ),
            "required_skills": "Python, SQL"
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 400


def test_workflow_rejects_non_list_skills():
    app = create_app(TestingConfig)
    client = app.test_client()

    response = client.post(
        "/api/v1/workflow/run",
        data={
            "resume": (
                BytesIO(b"sample"),
                "resume.pdf"
            ),
            "required_skills": '{"skill": "Python"}'
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 400
