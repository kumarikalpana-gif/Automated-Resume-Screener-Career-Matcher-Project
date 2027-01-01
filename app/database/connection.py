
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker
import os

load_dotenv()

_engine = None
_SessionLocal = None


def get_engine():
    global _engine

    if _engine is None:
        backend = os.environ.get(
            "DATABASE_BACKEND", "local"
        ).lower()

        if backend == "neon":
            neon_url = os.environ.get("NEON_DATABASE_URL")

            if not neon_url:
                raise RuntimeError(
                    "NEON_DATABASE_URL is not configured."
                )

            database_url = make_url(neon_url).set(
                drivername="postgresql+psycopg"
            )

            if database_url.query.get("sslmode") != "require":
                raise RuntimeError(
                    "Neon database connection must require SSL."
                )

        elif backend == "local":
            required_settings = [
                "POSTGRES_USER",
                "POSTGRES_PASSWORD",
                "POSTGRES_DB",
            ]

            if not all(os.environ.get(key) for key in required_settings):
                raise RuntimeError(
                    "Local PostgreSQL environment variables "
                    "are not configured."
                )

            database_url = URL.create(
                drivername="postgresql+psycopg",
                username=os.environ["POSTGRES_USER"],
                password=os.environ["POSTGRES_PASSWORD"],
                host="localhost",
                port=5432,
                database=os.environ["POSTGRES_DB"],
            )

        else:
            raise RuntimeError(
                "DATABASE_BACKEND must be 'local' or 'neon'."
            )

        _engine = create_engine(
            database_url,
            pool_pre_ping=True,
        )

    return _engine


def get_session_factory():
    global _SessionLocal

    if _SessionLocal is None:
        _SessionLocal = sessionmaker(
            bind=get_engine(),
            autoflush=False,
            expire_on_commit=False,
        )

    return _SessionLocal
