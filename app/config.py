
import os


APP_ENV = os.environ.get("APP_ENV", "development").lower()

SECRET_KEY = os.environ.get("SECRET_KEY")

if APP_ENV == "production" and not SECRET_KEY:
    raise RuntimeError(
        "SECRET_KEY must be configured in production."
    )


class Config:
    SECRET_KEY = SECRET_KEY or "local-development-key"

    DEBUG = (
        APP_ENV != "production"
        and os.environ.get("FLASK_DEBUG", "false").lower()
        in ("true", "1", "yes")
    )

    MAX_CONTENT_LENGTH = 11 * 1024 * 1024


class TestingConfig(Config):
    TESTING = True
    DEBUG = False
