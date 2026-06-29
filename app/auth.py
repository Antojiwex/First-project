"""Authentication utilities.

SECURITY: All protected endpoints must use @login_required.
Passwords are hashed with bcrypt; never stored in plain text.
"""

import functools
import hashlib
import hmac
import os
import secrets

from flask import abort, g, request, session


def generate_password_hash(password: str) -> str:
    """Hash a password using PBKDF2-SHA256 with a random salt."""
    salt = secrets.token_hex(16)
    hash_value = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), iterations=600_000
    )
    return f"{salt}${hash_value.hex()}"


def check_password_hash(stored_hash: str, password: str) -> bool:
    """Verify a password against its stored hash using constant-time comparison."""
    try:
        salt, hash_hex = stored_hash.split("$", 1)
    except ValueError:
        return False
    hash_value = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), iterations=600_000
    )
    return hmac.compare_digest(hash_value.hex(), hash_hex)


def login_required(func):
    """Decorator that ensures the user is authenticated.

    Returns 401 Unauthorized if no valid session exists.
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            abort(401, description="Authentication required")
        g.current_user_id = session["user_id"]
        return func(*args, **kwargs)

    return wrapper


def validate_api_key(func):
    """Decorator that validates an API key from the Authorization header.

    Expects: Authorization: Bearer <api_key>
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            abort(401, description="Missing or invalid Authorization header")

        provided_key = auth_header[7:]
        expected_key = os.environ.get("API_KEY")
        if not expected_key:
            abort(500, description="Server misconfigured: API_KEY not set")

        if not hmac.compare_digest(provided_key, expected_key):
            abort(401, description="Invalid API key")

        return func(*args, **kwargs)

    return wrapper
