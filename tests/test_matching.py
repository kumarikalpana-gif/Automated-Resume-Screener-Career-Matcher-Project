
import unittest

from app.matching import calculate_skill_match


class TestSkillMatching(unittest.TestCase):

    def test_perfect_match(self):
        result = calculate_skill_match(
            ["Python", "Flask", "SQL"],
            ["Python", "Flask", "SQL"]
        )

        self.assertEqual(result["match_percentage"], 100.0)
        self.assertEqual(len(result["missing_skills"]), 0)

    def test_partial_match(self):
        result = calculate_skill_match(
            ["Python", "Flask"],
            ["Python", "Flask", "SQL", "Docker"]
        )

        self.assertEqual(result["match_percentage"], 50.0)
        self.assertEqual(
            result["missing_skills"],
            ["SQL", "Docker"]
        )

    def test_no_match(self):
        result = calculate_skill_match(
            ["HTML", "CSS"],
            ["Python", "SQL"]
        )

        self.assertEqual(result["match_percentage"], 0.0)

    def test_case_insensitive_matching(self):
        result = calculate_skill_match(
            ["python", "FLASK"],
            ["Python", "Flask"]
        )

        self.assertEqual(result["match_percentage"], 100.0)

    def test_empty_required_skills(self):
        result = calculate_skill_match(
            ["Python", "Flask"],
            []
        )

        self.assertEqual(result["match_percentage"], 0.0)
        self.assertEqual(result["total_required_skills"], 0)

    def test_duplicate_required_skills(self):
        result = calculate_skill_match(
            ["Python"],
            ["Python", "Python", "SQL"]
        )

        self.assertEqual(result["match_percentage"], 50.0)
        self.assertEqual(result["total_required_skills"], 2)

    def test_ignores_invalid_skill_entries(self):
        result = calculate_skill_match(
            ["Python", "", None],
            ["Python", "", None]
        )

        self.assertEqual(result["match_percentage"], 100.0)
        self.assertEqual(result["total_required_skills"], 1)


if __name__ == "__main__":
    unittest.main()
