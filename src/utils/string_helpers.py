"""String manipulation utilities."""


def reverse_string(s: str) -> str:
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to a maximum length, adding a suffix if truncated."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length <= len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def count_words(s: str) -> int:
    """Count the number of words in a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return len(s.split())


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in s.split())


def remove_duplicates(s: str) -> str:
    """Remove duplicate characters from a string while preserving order."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    seen = set()
    result = []
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return "".join(result)
