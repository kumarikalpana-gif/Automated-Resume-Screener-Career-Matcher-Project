import json

from app.workflow.orchestrator import run_resume_workflow

from flask import Blueprint, jsonify, request
from werkzeug.utils import secure_filename

from app.matching import calculate_skill_match

from app.skill_extractor import extract_skills

from app.file_validator import (
    validate_resume_file,
    validate_file_content,
)
from app.resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx,
)

from app.storage.local_storage import save_resume, delete_resume
from app.database.resume_repository import save_resume_record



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

    safe_filename = secure_filename(filename)

    if not safe_filename:
        return jsonify({
            "status": "error",
            "message": "Invalid filename."
        }), 400

    file_bytes = uploaded_file.read()

    if not validate_file_content(filename, file_bytes):
        return jsonify({
            "status": "error",
            "message": "The uploaded file is invalid or corrupted."
        }), 400

    extension = "." + filename.rsplit(".", 1)[-1].lower()

    if extension == ".pdf":
        extracted_text = extract_text_from_pdf(file_bytes)
    else:
        extracted_text = extract_text_from_docx(file_bytes)

    if not extracted_text:
        return jsonify({
            "status": "error",
            "message": "No selectable text was found in the resume."
        }), 422

    detected_skills = extract_skills(extracted_text)

    storage_key = None

    try:
        storage_key = save_resume(file_bytes, extension)

        saved_resume = save_resume_record(
            original_filename=safe_filename,
            file_type=extension,
            file_size=len(file_bytes),
            storage_key=storage_key,
            detected_skills=detected_skills
        )

    except Exception:
        if storage_key is not None:
            try:
                delete_resume(storage_key)
            except OSError:
                pass

        return jsonify({
            "status": "error",
            "message": "Resume could not be saved. Please try again."
        }), 500

    return jsonify({
        "status": "success",
        "message": "Resume processed and saved successfully.",
        "resume_id": saved_resume.id,
        "detected_skills": detected_skills
    }), 201



@main.route("/matching/analyze", methods=["POST"])
def analyze_matching():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "A valid JSON request body is required."
        }), 400

    resume_skills = data.get("resume_skills")
    required_skills = data.get("required_skills")

    if not isinstance(resume_skills, list) or not isinstance(required_skills, list):
        return jsonify({
            "status": "error",
            "message": "resume_skills and required_skills must be lists."
        }), 400

    try:
        result = calculate_skill_match(
            resume_skills,
            required_skills
        )
    except ValueError as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    return jsonify({
        "status": "success",
        "matching_result": result
    }), 200


@main.route("/workflow/run", methods=["POST"])
def run_workflow():
    uploaded_file = request.files.get("resume")

    if uploaded_file is None:
        return jsonify({
            "status": "error",
            "message": "No resume file was provided."
        }), 400

    try:
        required_skills = json.loads(
            request.form.get("required_skills", "")
        )
    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Required skills must be valid JSON."
        }), 400

    if not isinstance(required_skills, list):
        return jsonify({
            "status": "error",
            "message": "Required skills must be a list."
        }), 400

    try:
        result = run_resume_workflow(
            filename=uploaded_file.filename or "",
            file_bytes=uploaded_file.read(),
            required_skills=required_skills
        )

        return jsonify(result), 200

    except ValueError as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    except Exception:
        return jsonify({
            "status": "error",
            "message": "The workflow could not be completed."
        }), 500