
import unittest

from app import create_app
from app.config import TestingConfig


class TestMatchingRoutes(unittest.TestCase):

    def setUp(self):
        self.app = create_app(TestingConfig)
        self.client = self.app.test_client()

    def test_successful_matching(self):
        response = self.client.post(
            "/api/v1/matching/analyze",
            json={
                "resume_skills": ["Python", "Flask"],
                "required_skills": ["Python", "Flask", "SQL", "Docker"]
            }
        )

        self.assertEqual(response.status_code, 200)

        result = response.json["matching_result"]

        self.assertEqual(result["match_percentage"], 50.0)
        self.assertEqual(result["matched_skills"], ["Python", "Flask"])
        self.assertEqual(result["missing_skills"], ["SQL", "Docker"])

    def test_rejects_missing_json(self):
        response = self.client.post(
            "/api/v1/matching/analyze"
        )

        self.assertEqual(response.status_code, 400)

    def test_rejects_invalid_skill_data(self):
        response = self.client.post(
            "/api/v1/matching/analyze",
            json={
                "resume_skills": "Python",
                "required_skills": ["Python"]
            }
        )

        self.assertEqual(response.status_code, 400)

    def test_accepts_empty_skill_lists(self):
        response = self.client.post(
            "/api/v1/matching/analyze",
            json={
                "resume_skills": [],
                "required_skills": []
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json["matching_result"]["match_percentage"],
            0.0
        )

    
    def test_rejects_more_than_100_resume_skills(self):
        response = self.client.post(
            "/api/v1/matching/analyze",
            json={
                "resume_skills": ["Python"] * 101,
                "required_skills": ["Python"]
            }
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json["status"], "error")

    def test_rejects_more_than_100_required_skills(self):
        response = self.client.post(
            "/api/v1/matching/analyze",
            json={
                "resume_skills": ["Python"],
                "required_skills": ["Skill"] * 101
            }
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json["status"], "error")






if __name__ == "__main__":
    unittest.main()
