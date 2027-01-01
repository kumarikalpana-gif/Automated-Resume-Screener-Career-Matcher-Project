import os


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "local-development-key"
    )

    DEBUG = os.environ.get(
        "FLASK_DEBUG",
        "false"
    ).lower() in ("true", "1", "yes")

    MAX_CONTENT_LENGTH = 11 * 1024 * 1024  # 11 MB total request limit  # 5 MB


class TestingConfig(Config):
    TESTING = True
    DEBUG = False