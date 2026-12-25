
import unittest
from io import BytesIO

import pymupdf
from docx import Document

from app.file_validator import (
    validate_resume_file,
    validate_file_content,
)


class TestFileValidator(unittest.TestCase):

    def test_accepts_pdf(self):
        self.assertTrue(validate_resume_file("resume.pdf"))

    def test_accepts_docx(self):
        self.assertTrue(validate_resume_file("resume.docx"))

    def test_accepts_uppercase_extension(self):
        self.assertTrue(validate_resume_file("resume.PDF"))

    def test_rejects_unsupported_extension(self):
        self.assertFalse(validate_resume_file("resume.txt"))

    def test_rejects_empty_filename(self):
        self.assertFalse(validate_resume_file(""))

    def test_rejects_missing_extension(self):
        self.assertFalse(validate_resume_file("resume"))

    def test_accepts_valid_pdf_content(self):
        pdf = pymupdf.open()
        pdf.new_page()
        pdf_bytes = pdf.tobytes()
        pdf.close()

        self.assertTrue(
            validate_file_content("resume.pdf", pdf_bytes)
        )

    def test_accepts_valid_docx_content(self):
        document = Document()
        document.add_paragraph("Sample resume")

        buffer = BytesIO()
        document.save(buffer)

        self.assertTrue(
            validate_file_content("resume.docx", buffer.getvalue())
        )

    def test_rejects_invalid_pdf_content(self):
        self.assertFalse(
            validate_file_content("resume.pdf", b"not a real PDF")
        )

    def test_rejects_invalid_docx_content(self):
        self.assertFalse(
            validate_file_content("resume.docx", b"not a real DOCX")
        )

    def test_rejects_empty_content(self):
        self.assertFalse(
            validate_file_content("resume.pdf", b"")
        )


if __name__ == "__main__":
    unittest.main()
