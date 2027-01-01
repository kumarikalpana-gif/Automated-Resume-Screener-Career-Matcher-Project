from app.database.connection import get_session_factory
from app.database.models import Job


def save_job_record(
    title: str,
    company: str,
    required_skills: list,
    job_description_filename: str,
    job_description_file_type: str,
    job_description_file_size: int,
    job_description_storage_key: str
):
    """Save job details and job-description metadata in PostgreSQL."""

    SessionLocal = get_session_factory()
    session = SessionLocal()

    try:
        job = Job(
            title=title,
            company=company,
            required_skills=required_skills,
            job_description_filename=job_description_filename,
            job_description_file_type=job_description_file_type,
            job_description_file_size=job_description_file_size,
            job_description_storage_key=job_description_storage_key
        )

        session.add(job)
        session.commit()
        session.refresh(job)

        return job

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()