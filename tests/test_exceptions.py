"""Tests for the custom exception hierarchy."""

from src.exceptions import (
    AppError,
    ConfigError,
    ConnectionError,
    FileProcessingError,
    ValidationError,
)


def test_app_error_message():
    exc = AppError("something broke")
    assert str(exc) == "something broke"


def test_app_error_with_cause():
    cause = ValueError("bad value")
    exc = AppError("wrapper", cause=cause)
    assert "caused by ValueError: bad value" in str(exc)
    assert exc.cause is cause


def test_config_error():
    exc = ConfigError("db_url", reason="must not be empty")
    assert "db_url" in str(exc)
    assert "must not be empty" in str(exc)
    assert exc.key == "db_url"
    assert isinstance(exc, AppError)


def test_file_processing_error():
    cause = PermissionError("access denied")
    exc = FileProcessingError("/tmp/x.csv", "read", cause=cause)
    assert exc.path == "/tmp/x.csv"
    assert exc.operation == "read"
    assert "caused by PermissionError" in str(exc)
    assert isinstance(exc, AppError)


def test_validation_error():
    exc = ValidationError("age", -1, "must be positive")
    assert exc.field == "age"
    assert exc.value == -1
    assert "must be positive" in str(exc)
    assert isinstance(exc, AppError)


def test_connection_error():
    cause = OSError("timed out")
    exc = ConnectionError("https://api.example.com", cause=cause)
    assert exc.service == "https://api.example.com"
    assert "caused by OSError" in str(exc)
    assert isinstance(exc, AppError)
