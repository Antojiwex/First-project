"""HTTP API client with proper error handling.

Demonstrates:
- Retries with exponential backoff
- Wrapping low-level exceptions into domain-specific ones
- Timeouts to prevent hanging
- Logging at appropriate levels
"""

import json
import logging
import time
import urllib.error
import urllib.request
from http.client import HTTPResponse

from src.exceptions import ConnectionError, ValidationError

logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT_SECONDS = 10
MAX_RETRIES = 3
BACKOFF_BASE_SECONDS = 1.0


def get_json(url: str, *, timeout: int = DEFAULT_TIMEOUT_SECONDS) -> dict:
    """Fetch JSON from a URL with retries.

    Args:
        url: The URL to fetch.
        timeout: Request timeout in seconds.

    Returns:
        Parsed JSON response as a dictionary.

    Raises:
        ValidationError: If the URL is empty or the response is not valid JSON.
        ConnectionError: If the request fails after all retries.
    """
    if not url:
        raise ValidationError("url", url, "must not be empty")

    last_exc: Exception | None = None

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response: HTTPResponse = urllib.request.urlopen(url, timeout=timeout)
            body = response.read().decode("utf-8")
            data = json.loads(body)
            if not isinstance(data, dict):
                raise ValidationError(
                    "response", type(data).__name__, "expected a JSON object"
                )
            return data
        except (urllib.error.URLError, OSError) as exc:
            last_exc = exc
            if attempt < MAX_RETRIES:
                wait = BACKOFF_BASE_SECONDS * (2 ** (attempt - 1))
                logger.warning(
                    "Request to %s failed (attempt %d/%d), retrying in %.1fs: %s",
                    url,
                    attempt,
                    MAX_RETRIES,
                    wait,
                    exc,
                )
                time.sleep(wait)
            else:
                logger.error(
                    "Request to %s failed after %d attempts: %s",
                    url,
                    MAX_RETRIES,
                    exc,
                )
        except json.JSONDecodeError as exc:
            raise ValidationError(
                "response", body[:100], "invalid JSON"
            ) from exc

    raise ConnectionError(url, cause=last_exc)


def post_json(
    url: str,
    payload: dict,
    *,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> dict:
    """POST JSON to a URL and return the parsed response.

    Args:
        url: The URL to post to.
        payload: Dictionary to send as JSON.
        timeout: Request timeout in seconds.

    Returns:
        Parsed JSON response.

    Raises:
        ValidationError: If url or payload is invalid.
        ConnectionError: If the request fails.
    """
    if not url:
        raise ValidationError("url", url, "must not be empty")
    if not isinstance(payload, dict):
        raise ValidationError(
            "payload", type(payload).__name__, "must be a dict"
        )

    try:
        data = json.dumps(payload).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ValidationError("payload", payload, "not JSON-serializable") from exc

    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        response: HTTPResponse = urllib.request.urlopen(req, timeout=timeout)
        body = response.read().decode("utf-8")
        result = json.loads(body)
        if not isinstance(result, dict):
            raise ValidationError(
                "response", type(result).__name__, "expected a JSON object"
            )
        return result
    except (urllib.error.URLError, OSError) as exc:
        raise ConnectionError(url, cause=exc) from exc
    except json.JSONDecodeError as exc:
        raise ValidationError(
            "response", body[:100], "invalid JSON"
        ) from exc
