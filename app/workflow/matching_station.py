
from app.matching import calculate_skill_match


def process_matching(
    detected_skills: list,
    required_skills: list
) -> dict:
    """
    Compare detected resume skills with job requirements.
    """

    result = calculate_skill_match(
        detected_skills,
        required_skills
    )

    return {
        **result,
        "status": "matching_completed"
    }
