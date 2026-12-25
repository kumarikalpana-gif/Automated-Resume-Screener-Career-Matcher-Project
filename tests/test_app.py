import unittest
from app import create_app
from app.config import TestingConfig


class TestResumeScreenerApp(unittest.TestCase):

    def setUp(self):
        # Create application using testing configuration
        self.app = create_app(TestingConfig)

        # Create a test client
        self.client = self.app.test_client()

    def test_homepage(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"Resume Screener & Career Matcher",
            response.data
        )

    def test_health_endpoint(self):
        response = self.client.get("/api/v1/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    def test_invalid_endpoint(self):
        response = self.client.get("/api/v1/unknown")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json["status"], "error")


if __name__ == "__main__":
    unittest.main()