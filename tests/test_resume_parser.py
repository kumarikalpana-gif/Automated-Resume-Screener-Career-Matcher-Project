
import unittest
from io import BytesIO

import pymupdf
from docx import Document

from app.resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx,
)


class TestResumeParser(unittest.TestCase):

    def test_pdf_text_extraction(self):
        pdf = pymupdf.open()
        page = pdf.new_page()
        page.insert_text((72, 72), "Python Developer Resume")
        pdf_bytes = pdf.tobytes()
        pdf.close()

        extracted_text = extract_text_from_pdf(pdf_bytes)

        self.assertIn("Python Developer Resume", extracted_text)

    def test_docx_text_extraction(self):
        document = Document()
        document.add_paragraph("Python Developer Resume")
        document.add_paragraph("Skills: Python, Flask")

        buffer = BytesIO()
        document.save(buffer)

        extracted_text = extract_text_from_docx(buffer.getvalue())

        self.assertIn("Python Developer Resume", extracted_text)
        self.assertIn("Skills: Python, Flask", extracted_text)


if __name__ == "__main__":
    unittest.main()
