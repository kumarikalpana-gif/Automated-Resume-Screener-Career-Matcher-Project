
import unittest
from io import BytesIO
from types import SimpleNamespace
from unittest.mock import patch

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
        page.insert_text(
            (72, 72),
            "Python Developer Resume with Flask and SQL"
        )
        pdf_bytes = pdf.tobytes()
        pdf.close()
        return pdf_bytes

    def create_test_docx(self):
        document = Document()
        document.add_paragraph(
            "Python Developer Resume with Flask and SQL"
        )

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

    @patch("app.routes.save_resume_record")
    @patch("app.routes.save_resume")
    def test_processes_valid_pdf(
        self,
        mock_save_resume,
        mock_save_record
    ):
        mock_save_resume.return_value = "resumes/test.pdf"
        mock_save_record.return_value = SimpleNamespace(id=1)

        response = self.client.post(
            "/api/v1/resumes/parse",
            data={
                "resume": (
                    BytesIO(self.create_test_pdf()),
                    "resume.pdf"
                )
            }
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json["status"], "success")
        self.assertEqual(response.json["resume_id"], 1)

        self.assertEqual(
            response.json["detected_skills"],
            ["Python", "Flask", "SQL"]
        )

        self.assertNotIn("extracted_text", response.json)

        mock_save_resume.assert_called_once()
        mock_save_record.assert_called_once()

    @patch("app.routes.save_resume_record")
    @patch("app.routes.save_resume")
    def test_processes_valid_docx(
        self,
        mock_save_resume,
        mock_save_record
    ):
        mock_save_resume.return_value = "resumes/test.docx"
        mock_save_record.return_value = SimpleNamespace(id=2)

        response = self.client.post(
            "/api/v1/resumes/parse",
            data={
                "resume": (
                    BytesIO(self.create_test_docx()),
                    "resume.docx"
                )
            }
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json["status"], "success")
        self.assertEqual(response.json["resume_id"], 2)

        self.assertEqual(
            response.json["detected_skills"],
            ["Python", "Flask", "SQL"]
        )

        self.assertNotIn("extracted_text", response.json)

        mock_save_resume.assert_called_once()
        mock_save_record.assert_called_once()



    @patch("app.routes.delete_resume")
    @patch("app.routes.save_resume_record")
    @patch("app.routes.save_resume")
    def test_deletes_file_when_database_save_fails(
        self,
        mock_save_resume,
        mock_save_record,
        mock_delete_resume
    ):
        mock_save_resume.return_value = "resumes/test.pdf"
        mock_save_record.side_effect = Exception(
            "Database connection failed"
        )

        response = self.client.post(
            "/api/v1/resumes/parse",
            data={
                "resume": (
                    BytesIO(self.create_test_pdf()),
                    "resume.pdf"
                )
            }
        )

        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json["status"], "error")

        mock_delete_resume.assert_called_once_with(
            "resumes/test.pdf"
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
