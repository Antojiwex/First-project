"""Application configuration loaded from environment variables.

SECURITY: Never hardcode secrets. All sensitive values come from env vars.
"""

import os


class Config:
    """Base configuration."""

    SECRET_KEY = os.environ.get("SECRET_KEY")
    if not SECRET_KEY:
        raise RuntimeError("SECRET_KEY environment variable is required")

    DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///app.db")
    DEBUG = False
    TESTING = False

    # CORS: restrict to specific origins in production
    CORS_ORIGINS = os.environ.get("CORS_ORIGINS", "").split(",")

    # Session security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = os.environ.get("SESSION_COOKIE_SECURE", "true").lower() == "true"
    SESSION_COOKIE_SAMESITE = "Lax"


class DevelopmentConfig(Config):
    """Development configuration."""

    DEBUG = False  # Even in dev, avoid DEBUG=True to prevent debug endpoint exposure
    SESSION_COOKIE_SECURE = False
    CORS_ORIGINS = ["http://localhost:3000"]


class ProductionConfig(Config):
    """Production configuration."""

    SESSION_COOKIE_SECURE = True


class TestingConfig(Config):
    """Testing configuration."""

    TESTING = True
    SESSION_COOKIE_SECURE = False


config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}
