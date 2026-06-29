"""Custom exception hierarchy for the application.

Provides structured, meaningful exceptions instead of generic ones.
Each exception carries context about what went wrong and why.
"""


class AppError(Exception):
    """Base exception for all application errors."""

    def __init__(self, message: str, *, cause: Exception | None = None) -> None:
        super().__init__(message)
        self.cause = cause

    def __str__(self) -> str:
        msg = super().__str__()
        if self.cause:
            return f"{msg} (caused by {type(self.cause).__name__}: {self.cause})"
        return msg


class ConfigError(AppError):
    """Raised when configuration is missing or invalid."""

    def __init__(self, key: str, reason: str = "missing") -> None:
        self.key = key
        super().__init__(f"Configuration error for '{key}': {reason}")


class FileProcessingError(AppError):
    """Raised when a file cannot be read, parsed, or written."""

    def __init__(
        self, path: str, operation: str, *, cause: Exception | None = None
    ) -> None:
        self.path = path
        self.operation = operation
        super().__init__(
            f"Failed to {operation} file '{path}'",
            cause=cause,
        )


class ValidationError(AppError):
    """Raised when input data fails validation."""

    def __init__(self, field: str, value: object, reason: str) -> None:
        self.field = field
        self.value = value
        super().__init__(f"Validation failed for '{field}': {reason} (got {value!r})")


class ConnectionError(AppError):
    """Raised when an external service connection fails."""

    def __init__(
        self, service: str, *, cause: Exception | None = None
    ) -> None:
        self.service = service
        super().__init__(f"Failed to connect to '{service}'", cause=cause)
