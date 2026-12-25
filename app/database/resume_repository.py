from app.database.connection import get_session_factory
from app.database.models import Resume


def save_resume_record(
    original_filename: str,
    file_type: str,
    file_size: int,
    storage_key: str,
    detected_skills: list
):
    """Save resume metadata and detected skills in PostgreSQL."""

    SessionLocal = get_session_factory()
    session = SessionLocal()

    try:
        resume = Resume(
            original_filename=original_filename,
            file_type=file_type,
            file_size=file_size,
            storage_key=storage_key,
            detected_skills=detected_skills
        )

        session.add(resume)
        session.commit()
        session.refresh(resume)

        return resume

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()