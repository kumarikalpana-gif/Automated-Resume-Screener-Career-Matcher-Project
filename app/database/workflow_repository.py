
from app.database.connection import get_session_factory
from app.database.models import Job, Resume, MatchResult


def save_workflow_records(
    job_data: dict,
    resume_data: dict,
    matching_result: dict
) -> dict:
    """Save the job, resume, and matching result in one transaction."""

    SessionLocal = get_session_factory()
    session = SessionLocal()

    try:
        job = Job(
            title=job_data["title"],
            company=job_data["company"],
            required_skills=job_data["required_skills"],
            job_description_filename=job_data["filename"],
            job_description_file_type=job_data["file_type"],
            job_description_file_size=job_data["file_size"],
            job_description_storage_key=job_data["storage_key"]
        )

        resume = Resume(
            original_filename=resume_data["filename"],
            file_type=resume_data["file_type"],
            file_size=resume_data["file_size"],
            storage_key=resume_data["storage_key"],
            detected_skills=resume_data["detected_skills"]
        )

        session.add_all([job, resume])
        session.flush()

        match = MatchResult(
            job_id=job.id,
            resume_id=resume.id,
            match_percentage=matching_result["match_percentage"],
            matched_skills=matching_result["matched_skills"],
            missing_skills=matching_result["missing_skills"]
        )

        session.add(match)
        session.commit()

        return {
            "job_id": job.id,
            "resume_id": resume.id,
            "match_result_id": match.id
        }

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()
