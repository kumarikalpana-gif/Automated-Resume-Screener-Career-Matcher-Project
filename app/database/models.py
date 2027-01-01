from sqlalchemy import String, Integer, DateTime, JSON, Float, ForeignKey, UniqueConstraint, func

from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    DateTime,
    JSON,
    Float,
    ForeignKey,
    func,
)

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Resume(Base):
    __tablename__ = "resumes"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    original_filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    file_type: Mapped[str] = mapped_column(
        String(10),
        nullable=False
    )

    file_size: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    storage_key: Mapped[str] = mapped_column(
        String(500),
        unique=True,
        nullable=False
    )

    detected_skills: Mapped[list] = mapped_column(
        JSON,
        default=list,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )



class Job(Base):
    __tablename__ = "jobs"


    __table_args__ = (
        UniqueConstraint(
            "job_description_storage_key",
            name="uq_jobs_job_description_storage_key"
        ),
    )


    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    company: Mapped[str] = mapped_column(String(255), nullable=False)
    required_skills: Mapped[list] = mapped_column(JSON, default=list, nullable=False)

    job_description_filename: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )
    job_description_file_type: Mapped[str | None] = mapped_column(
        String(10), nullable=True
    )
    job_description_file_size: Mapped[int | None] = mapped_column(
        Integer, nullable=True
    )
    job_description_storage_key: Mapped[str | None] = mapped_column(
        String(500), nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )


class MatchResult(Base):
    __tablename__ = "match_results"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    resume_id: Mapped[int] = mapped_column(
        ForeignKey("resumes.id"),
        nullable=False
    )

    job_id: Mapped[int] = mapped_column(
        ForeignKey("jobs.id"),
        nullable=False
    )

    match_percentage: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    matched_skills: Mapped[list] = mapped_column(
        JSON,
        default=list,
        nullable=False
    )

    missing_skills: Mapped[list] = mapped_column(
        JSON,
        default=list,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )