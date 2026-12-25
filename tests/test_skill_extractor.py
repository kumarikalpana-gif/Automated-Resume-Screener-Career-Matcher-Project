
import unittest

from app.skill_extractor import extract_skills


class TestSkillExtractor(unittest.TestCase):

    def test_extracts_multiple_skills(self):
        text = "Experienced Python developer with Flask, SQL and Docker."

        result = extract_skills(text)

        self.assertEqual(
            result,
            ["Python", "Flask", "SQL", "Docker"]
        )

    def test_case_insensitive_extraction(self):
        text = "PYTHON, flask and POSTGRESQL"

        result = extract_skills(text)

        self.assertEqual(
            result,
            ["Python", "Flask", "PostgreSQL"]
        )

    def test_ignores_partial_word_matches(self):
        text = "The candidate understands JavaScript."

        result = extract_skills(text)

        self.assertIn("JavaScript", result)
        self.assertNotIn("Java", result)

    def test_returns_empty_for_no_skills(self):
        result = extract_skills(
            "Experienced professional with strong communication skills."
        )

        self.assertEqual(result, [])

    def test_returns_empty_for_empty_text(self):
        self.assertEqual(extract_skills(""), [])

    def test_returns_empty_for_invalid_input(self):
        self.assertEqual(extract_skills(None), [])


if __name__ == "__main__":
    unittest.main()
