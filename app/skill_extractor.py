
import re


KNOWN_SKILLS = [
    "Python",
    "Java",
    "JavaScript",
    "TypeScript",
    "Flask",
    "Django",
    "SQL",
    "PostgreSQL",
    "MySQL",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Docker",
    "Kubernetes",
    "AWS",
    "Azure",
    "Git",
    "Linux",
    "REST API",
    "Machine Learning",
]


def extract_skills(text: str) -> list:
    """
    Identify known skills mentioned in resume text.
    """

    if not isinstance(text, str) or not text.strip():
        return []

    found_skills = []

    for skill in KNOWN_SKILLS:
        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
