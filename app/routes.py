
from flask import Blueprint, jsonify, request

from app.file_validator import (
    validate_resume_file,
    validate_file_content,
)
from app.resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx,
)

main = Blueprint("main", __name__)


@main.route("/", methods=["GET"])
def api_home():
    return "Resume Screener API is running!"


@main.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "application": "Resume Screener & Career Matcher"
    }), 200


@main.route("/resumes/parse", methods=["POST"])
def parse_resume():
    uploaded_file = request.files.get("resume")

    if uploaded_file is None:
        return jsonify({
            "status": "error",
            "message": "No resume file was provided."
        }), 400

    filename = uploaded_file.filename or ""

    if not validate_resume_file(filename):
        return jsonify({
            "status": "error",
            "message": "Only PDF and DOCX files are allowed."
        }), 400

    file_bytes = uploaded_file.read()

    if not validate_file_content(filename, file_bytes):
        return jsonify({
            "status": "error",
            "message": "The uploaded file is invalid or corrupted."
        }), 400

    extension = filename.lower().rsplit(".", 1)[-1]

    if extension == "pdf":
        extracted_text = extract_text_from_pdf(file_bytes)
    else:
        extracted_text = extract_text_from_docx(file_bytes)

    if not extracted_text:
        return jsonify({
            "status": "error",
            "message": "No selectable text was found in the resume."
        }), 422

    return jsonify({
        "status": "success",
        "message": "Resume processed successfully.",
        "extracted_text": extracted_text
    }), 200
