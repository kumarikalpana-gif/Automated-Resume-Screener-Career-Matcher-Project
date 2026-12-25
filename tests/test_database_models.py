import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database.models import Base, Resume, Job, MatchResult


@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    TestingSession = sessionmaker(
        bind=engine,
        expire_on_commit=False
    )

    session = TestingSession()

    yield session

    session.close()
    engine.dispose()


def test_all_database_tables_are_registered():
    expected_tables = {
        "resumes",
        "jobs",
        "match_results"
    }

    actual_tables = set(Base.metadata.tables.keys())

    assert actual_tables == expected_tables


def test_resume_model_has_correct_table_name():
    assert Resume.__tablename__ == "resumes"


def test_job_model_has_correct_table_name():
    assert Job.__tablename__ == "jobs"


def test_match_result_model_has_correct_table_name():
    assert MatchResult.__tablename__ == "match_results"


def test_resume_can_be_saved_and_retrieved(db_session):
    resume = Resume(
        original_filename="sample_resume.pdf",
        file_type=".pdf",
        file_size=1024,
        storage_key="test/sample_resume.pdf",
        detected_skills=["Python", "SQL"]
    )

    db_session.add(resume)
    db_session.commit()

    saved_resume = db_session.query(Resume).first()

    assert saved_resume is not None
    assert saved_resume.original_filename == "sample_resume.pdf"
    assert saved_resume.detected_skills == ["Python", "SQL"]