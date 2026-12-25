import os


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "local-development-key"
    )

    DEBUG = True
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB

class TestingConfig(Config):
    TESTING = True
    DEBUG = False