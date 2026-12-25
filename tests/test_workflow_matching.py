
import pytest

from app.workflow.matching_station import process_matching


def test_calculates_correct_match_percentage():
    result = process_matching(
        ["Python", "Flask", "SQL"],
        ["Python", "Flask", "Docker", "SQL"]
    )

    assert result["match_percentage"] == 75.0
    assert result["matched_skills"] == [
        "Python", "Flask", "SQL"
    ]
    assert result["missing_skills"] == ["Docker"]
    assert result["status"] == "matching_completed"


def test_returns_zero_when_no_skills_match():
    result = process_matching(
        ["Java"],
        ["Python", "SQL"]
    )

    assert result["match_percentage"] == 0.0
    assert result["matched_skills"] == []
    assert result["missing_skills"] == ["Python", "SQL"]


def test_handles_empty_required_skills():
    result = process_matching(
        ["Python"],
        []
    )

    assert result["match_percentage"] == 0.0
    assert result["total_required_skills"] == 0


def test_rejects_invalid_resume_skills():
    with pytest.raises(ValueError):
        process_matching(
            "Python",
            ["Python", "SQL"]
        )


def test_rejects_invalid_required_skills():
    with pytest.raises(ValueError):
        process_matching(
            ["Python"],
            "Python"
        )
