
def calculate_skill_match(resume_skills, required_skills):
    """
    Compare resume skills with job-required skills.

    Match Percentage =
    (Matched Required Skills / Total Required Skills) * 100
    """

    if not isinstance(resume_skills, list):
        raise ValueError("resume_skills must be a list.")

    if not isinstance(required_skills, list):
        raise ValueError("required_skills must be a list.")

    if len(resume_skills) > 100 or len(required_skills) > 100:
        raise ValueError("Each skill list can contain at most 100 entries.")


    # Normalize skills to make comparison case-insensitive.
    resume_set = {
        skill.strip().casefold()
        for skill in resume_skills
        if isinstance(skill, str) and skill.strip()
    }

    # Preserve the original spelling while removing duplicates.
    unique_required = []
    seen = set()

    for skill in required_skills:
        if not isinstance(skill, str) or not skill.strip():
            continue

        normalized = skill.strip().casefold()

        if normalized not in seen:
            seen.add(normalized)
            unique_required.append(skill.strip())

    matched_skills = [
        skill for skill in unique_required
        if skill.casefold() in resume_set
    ]

    missing_skills = [
        skill for skill in unique_required
        if skill.casefold() not in resume_set
    ]

    total_required = len(unique_required)

    if total_required == 0:
        match_percentage = 0.0
    else:
        match_percentage = (
            len(matched_skills) / total_required
        ) * 100

    return {
        "match_percentage": round(match_percentage, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "total_required_skills": total_required
    }
