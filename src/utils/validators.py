"""Data validation utilities."""

import re


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    if not isinstance(email, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    if not isinstance(url, str):
        raise TypeError("Input must be a string")
    pattern = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$"
    return bool(re.match(pattern, url))


def is_valid_phone(phone: str) -> bool:
    """Validate a phone number format (supports various formats)."""
    if not isinstance(phone, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[\s\-\(\)\.]", "", phone)
    pattern = r"^\+?\d{10,15}$"
    return bool(re.match(pattern, cleaned))


def is_strong_password(password: str) -> tuple[bool, list[str]]:
    """
    Check if a password is strong.

    Returns a tuple of (is_valid, list of issues).
    A strong password must:
    - Be at least 8 characters long
    - Contain at least one uppercase letter
    - Contain at least one lowercase letter
    - Contain at least one digit
    - Contain at least one special character
    """
    if not isinstance(password, str):
        raise TypeError("Input must be a string")

    issues = []

    if len(password) < 8:
        issues.append("Must be at least 8 characters long")
    if not re.search(r"[A-Z]", password):
        issues.append("Must contain at least one uppercase letter")
    if not re.search(r"[a-z]", password):
        issues.append("Must contain at least one lowercase letter")
    if not re.search(r"\d", password):
        issues.append("Must contain at least one digit")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        issues.append("Must contain at least one special character")

    return (len(issues) == 0, issues)


def is_valid_ip(ip: str) -> bool:
    """Validate an IPv4 address."""
    if not isinstance(ip, str):
        raise TypeError("Input must be a string")
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_valid_date(date_str: str, fmt: str = "YYYY-MM-DD") -> bool:
    """Validate a date string against a format."""
    if not isinstance(date_str, str):
        raise TypeError("Input must be a string")

    if fmt == "YYYY-MM-DD":
        pattern = r"^\d{4}-\d{2}-\d{2}$"
        if not re.match(pattern, date_str):
            return False
        parts = date_str.split("-")
        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
        if month < 1 or month > 12:
            return False
        days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
            days_in_month[1] = 29
        if day < 1 or day > days_in_month[month - 1]:
            return False
        return True
    return False
