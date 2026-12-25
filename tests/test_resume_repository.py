import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database.models import Base, Resume
from app.database import resume_repository


@pytest.fixture
def test_database(monkeypatch):
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    TestingSession = sessionmaker(
        bind=engine,
        expire_on_commit=False
    )

    monkeypatch.setattr(
        resume_repository,
        "get_session_factory",
        lambda: TestingSession
    )

    yield TestingSession

    engine.dispose()


def test_save_resume_record(test_database):
    saved_resume = resume_repository.save_resume_record(
        original_filename="sample_resume.pdf",
        file_type=".pdf",
        file_size=1024,
        storage_key="resumes/test123.pdf",
        detected_skills=["Python", "SQL"]
    )

    assert saved_resume.id is not None
    assert saved_resume.original_filename == "sample_resume.pdf"
    assert saved_resume.file_type == ".pdf"
    assert saved_resume.file_size == 1024
    assert saved_resume.storage_key == "resumes/test123.pdf"
    assert saved_resume.detected_skills == ["Python", "SQL"]


def test_saved_resume_exists_in_database(test_database):
    resume_repository.save_resume_record(
        original_filename="another_resume.docx",
        file_type=".docx",
        file_size=2048,
        storage_key="resumes/test456.docx",
        detected_skills=["Java", "Docker"]
    )

    session = test_database()

    try:
        saved_resume = session.query(Resume).first()

        assert saved_resume is not None
        assert saved_resume.detected_skills == ["Java", "Docker"]
    finally:
        session.close()