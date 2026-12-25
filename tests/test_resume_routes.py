
import unittest
from io import BytesIO

import pymupdf
from docx import Document

from app import create_app
from app.config import TestingConfig


class TestResumeRoutes(unittest.TestCase):

    def setUp(self):
        self.app = create_app(TestingConfig)
        self.client = self.app.test_client()

    def create_test_pdf(self):
        pdf = pymupdf.open()
        page = pdf.new_page()
        page.insert_text((72, 72), "Python Developer Resume with Flask and SQL")
        pdf_bytes = pdf.tobytes()
        pdf.close()
        return pdf_bytes

    def create_test_docx(self):
        document = Document()
        document.add_paragraph("Python Developer Resume with Flask and SQL")

        buffer = BytesIO()
        document.save(buffer)
        return buffer.getvalue()

    def test_rejects_missing_file(self):
        response = self.client.post("/api/v1/resumes/parse")
        self.assertEqual(response.status_code, 400)

    def test_rejects_unsupported_file(self):
        response = self.client.post(
            "/api/v1/resumes/parse",
            data={
                "resume": (BytesIO(b"sample text"), "resume.txt")
            }
        )
        self.assertEqual(response.status_code, 400)

    def test_rejects_corrupted_pdf(self):
        response = self.client.post(
            "/api/v1/resumes/parse",
            data={
                "resume": (BytesIO(b"invalid PDF"), "resume.pdf")
            }
        )
        self.assertEqual(response.status_code, 400)

    def test_processes_valid_pdf(self):
        response = self.client.post(
            "/api/v1/resumes/parse",
            data={
                "resume": (
                    BytesIO(self.create_test_pdf()),
                    "resume.pdf"
                )
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "success")
        self.assertIn(
            "Python Developer Resume",
            response.json["extracted_text"]
        )

        self.assertEqual(
            response.get_json()["detected_skills"],
            ["Python", "Flask", "SQL"]
        )

    def test_processes_valid_docx(self):
        response = self.client.post(
            "/api/v1/resumes/parse",
            data={
                "resume": (
                    BytesIO(self.create_test_docx()),
                    "resume.docx"
                )
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "success")
        self.assertIn(
            "Python Developer Resume",
            response.json["extracted_text"]
        )

        self.assertEqual(
            response.get_json()["detected_skills"],
            ["Python", "Flask", "SQL"]
        )


    def test_rejects_oversized_file(self):
        oversized_content = b"A" * (5 * 1024 * 1024 + 1)

        response = self.client.post(
            "/api/v1/resumes/parse",
            data={
                "resume": (
                    BytesIO(oversized_content),
                    "large_resume.pdf"
                )
            }
        )

        self.assertEqual(response.status_code, 413)
        self.assertEqual(response.json["status"], "error")
        self.assertIn("5 MB", response.json["message"])




if __name__ == "__main__":
    unittest.main()

