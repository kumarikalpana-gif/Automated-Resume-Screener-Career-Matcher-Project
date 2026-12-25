from dotenv import load_dotenv
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker
import os

# Load environment variables from the project's .env file.
load_dotenv()

_engine = None
_SessionLocal = None


def get_engine():
    global _engine

    if _engine is None:
        database_url = URL.create(
            drivername="postgresql+psycopg",
            username=os.environ.get("POSTGRES_USER"),
            password=os.environ.get("POSTGRES_PASSWORD"),
            host="localhost",
            port=5432,
            database=os.environ.get("POSTGRES_DB"),
        )

        if not all([
            os.environ.get("POSTGRES_USER"),
            os.environ.get("POSTGRES_PASSWORD"),
            os.environ.get("POSTGRES_DB"),
        ]):
            raise RuntimeError(
                "PostgreSQL environment variables are not configured."
            )

        _engine = create_engine(
            database_url,
            pool_pre_ping=True
        )

    return _engine


def get_session_factory():
    global _SessionLocal

    if _SessionLocal is None:
        _SessionLocal = sessionmaker(
            bind=get_engine(),
            autoflush=False,
            expire_on_commit=False
        )

    return _SessionLocal