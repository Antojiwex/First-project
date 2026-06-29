"""Application entry point with top-level error handling.

Demonstrates:
- Structured top-level exception handling
- Proper exit codes
- Logging setup
- Catching specific exceptions, not bare `except`
"""

import logging
import sys

from src.config import load_config
from src.exceptions import AppError, ConfigError, FileProcessingError
from src.file_processor import process_records, read_csv, write_csv

logger = logging.getLogger(__name__)


def setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[logging.StreamHandler(sys.stderr)],
    )


def run(config_path: str, input_csv: str, output_csv: str) -> None:
    """Run the processing pipeline.

    Args:
        config_path: Path to the JSON config file.
        input_csv: Path to the input CSV file.
        output_csv: Path for the output CSV file.

    Raises:
        ConfigError: If configuration is invalid.
        FileProcessingError: If file I/O fails.
    """
    config = load_config(config_path)
    logger.info("Running %s v%s", config["app_name"], config["version"])

    required_fields = config.get("required_fields", [])
    if not required_fields:
        raise ConfigError("required_fields", reason="must be a non-empty list")

    records = read_csv(input_csv)
    validated = process_records(records, required_fields)

    fieldnames = list(validated[0].keys()) if validated else required_fields
    write_csv(output_csv, validated, fieldnames)

    logger.info("Pipeline complete: %d records written to %s", len(validated), output_csv)


def main() -> int:
    """Parse arguments and run with proper exit codes."""
    setup_logging()

    if len(sys.argv) != 4:
        print(
            f"Usage: {sys.argv[0]} <config.json> <input.csv> <output.csv>",
            file=sys.stderr,
        )
        return 2

    config_path, input_csv, output_csv = sys.argv[1], sys.argv[2], sys.argv[3]

    try:
        run(config_path, input_csv, output_csv)
    except ConfigError as exc:
        logger.error("Configuration error: %s", exc)
        return 1
    except FileProcessingError as exc:
        logger.error("File error: %s", exc)
        return 1
    except AppError as exc:
        logger.error("Application error: %s", exc)
        return 1
    except KeyboardInterrupt:
        logger.info("Interrupted by user")
        return 130

    return 0


if __name__ == "__main__":
    sys.exit(main())
