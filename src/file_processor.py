"""File processing utilities with proper error handling.

Demonstrates:
- Context managers for guaranteed resource cleanup
- Exception chaining with `raise ... from`
- Logging errors before re-raising
- Never silently swallowing exceptions
"""

import csv
import logging
from pathlib import Path

from src.exceptions import FileProcessingError, ValidationError

logger = logging.getLogger(__name__)


def read_csv(path: str) -> list[dict[str, str]]:
    """Read a CSV file and return rows as dictionaries.

    Args:
        path: Path to the CSV file.

    Returns:
        List of row dictionaries.

    Raises:
        FileProcessingError: If the file cannot be read or parsed.
    """
    file_path = Path(path)

    if not file_path.exists():
        raise FileProcessingError(path, "read", cause=FileNotFoundError(path))

    try:
        with open(file_path, newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
    except OSError as exc:
        raise FileProcessingError(path, "read", cause=exc) from exc
    except csv.Error as exc:
        raise FileProcessingError(path, "parse", cause=exc) from exc

    logger.info("Read %d rows from %s", len(rows), path)
    return rows


def write_csv(path: str, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    """Write rows to a CSV file.

    Args:
        path: Destination file path.
        rows: Row data to write.
        fieldnames: Column headers.

    Raises:
        ValidationError: If rows or fieldnames are empty.
        FileProcessingError: If writing fails.
    """
    if not fieldnames:
        raise ValidationError("fieldnames", fieldnames, "must not be empty")
    if not rows:
        raise ValidationError("rows", rows, "must not be empty")

    try:
        with open(path, "w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    except OSError as exc:
        raise FileProcessingError(path, "write", cause=exc) from exc

    logger.info("Wrote %d rows to %s", len(rows), path)


def process_records(
    records: list[dict[str, str]],
    required_fields: list[str],
) -> list[dict[str, str]]:
    """Validate and normalize records.

    Args:
        records: Raw row data.
        required_fields: Fields that must be present and non-empty.

    Returns:
        Validated records with stripped whitespace.

    Raises:
        ValidationError: If any record is missing a required field.
    """
    validated: list[dict[str, str]] = []

    for i, record in enumerate(records):
        for field in required_fields:
            if field not in record:
                raise ValidationError(
                    field,
                    None,
                    f"missing in record {i}",
                )
            if not record[field].strip():
                raise ValidationError(
                    field,
                    record[field],
                    f"empty in record {i}",
                )

        validated.append({k: v.strip() for k, v in record.items()})

    logger.info("Validated %d records", len(validated))
    return validated
