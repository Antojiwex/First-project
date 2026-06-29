"""Input validation utilities.

SECURITY: All user input must be validated before processing.
Never trust client-side data — always re-validate on the server.
"""

import re

# Constraints
USERNAME_MIN_LENGTH = 3
USERNAME_MAX_LENGTH = 30
PASSWORD_MIN_LENGTH = 8
PASSWORD_MAX_LENGTH = 128
TITLE_MAX_LENGTH = 200
DESCRIPTION_MAX_LENGTH = 2000
EMAIL_MAX_LENGTH = 254

# Patterns
USERNAME_PATTERN = re.compile(r"^[a-zA-Z0-9_-]+$")
EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


class ValidationError(Exception):
    """Raised when input validation fails."""

    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def validate_username(username: str) -> str:
    """Validate and sanitize a username."""
    if not username or not isinstance(username, str):
        raise ValidationError("username", "Username is required")

    username = username.strip()

    if len(username) < USERNAME_MIN_LENGTH:
        raise ValidationError(
            "username", f"Username must be at least {USERNAME_MIN_LENGTH} characters"
        )
    if len(username) > USERNAME_MAX_LENGTH:
        raise ValidationError(
            "username", f"Username must be at most {USERNAME_MAX_LENGTH} characters"
        )
    if not USERNAME_PATTERN.match(username):
        raise ValidationError(
            "username", "Username may only contain letters, numbers, hyphens, and underscores"
        )
    return username


def validate_email(email: str) -> str:
    """Validate an email address."""
    if not email or not isinstance(email, str):
        raise ValidationError("email", "Email is required")

    email = email.strip().lower()

    if len(email) > EMAIL_MAX_LENGTH:
        raise ValidationError("email", f"Email must be at most {EMAIL_MAX_LENGTH} characters")
    if not EMAIL_PATTERN.match(email):
        raise ValidationError("email", "Invalid email address format")
    return email


def validate_password(password: str) -> str:
    """Validate a password meets minimum security requirements."""
    if not password or not isinstance(password, str):
        raise ValidationError("password", "Password is required")

    if len(password) < PASSWORD_MIN_LENGTH:
        raise ValidationError(
            "password", f"Password must be at least {PASSWORD_MIN_LENGTH} characters"
        )
    if len(password) > PASSWORD_MAX_LENGTH:
        raise ValidationError(
            "password", f"Password must be at most {PASSWORD_MAX_LENGTH} characters"
        )
    return password


def validate_title(title: str) -> str:
    """Validate an item title."""
    if not title or not isinstance(title, str):
        raise ValidationError("title", "Title is required")

    title = title.strip()

    if not title:
        raise ValidationError("title", "Title cannot be empty")
    if len(title) > TITLE_MAX_LENGTH:
        raise ValidationError(
            "title", f"Title must be at most {TITLE_MAX_LENGTH} characters"
        )
    return title


def validate_description(description: str | None) -> str | None:
    """Validate an optional item description."""
    if description is None:
        return None
    if not isinstance(description, str):
        raise ValidationError("description", "Description must be a string")

    description = description.strip()

    if len(description) > DESCRIPTION_MAX_LENGTH:
        raise ValidationError(
            "description",
            f"Description must be at most {DESCRIPTION_MAX_LENGTH} characters",
        )
    return description if description else None
