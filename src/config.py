"""Configuration loader with proper error handling.

Demonstrates:
- Raising specific exceptions instead of returning None or empty defaults
- Chaining exceptions with `from` to preserve the original cause
- Validating early and failing fast
"""

import json
import logging
from pathlib import Path

from src.exceptions import ConfigError, FileProcessingError

logger = logging.getLogger(__name__)


def load_config(path: str) -> dict:
    """Load and validate a JSON configuration file.

    Args:
        path: Path to the JSON config file.

    Returns:
        Parsed configuration dictionary.

    Raises:
        FileProcessingError: If the file cannot be read or parsed.
        ConfigError: If required keys are missing.
    """
    config_path = Path(path)

    if not config_path.exists():
        raise FileProcessingError(path, "read", cause=FileNotFoundError(path))

    try:
        raw = config_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise FileProcessingError(path, "read", cause=exc) from exc

    try:
        config = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise FileProcessingError(path, "parse", cause=exc) from exc

    if not isinstance(config, dict):
        raise FileProcessingError(
            path, "parse", cause=TypeError(f"Expected dict, got {type(config).__name__}")
        )

    _validate_required_keys(config, ["app_name", "version"])
    logger.info("Configuration loaded from %s", path)
    return config


def _validate_required_keys(config: dict, keys: list[str]) -> None:
    for key in keys:
        if key not in config:
            raise ConfigError(key, reason="missing from config file")
        if not config[key]:
            raise ConfigError(key, reason="must not be empty")
