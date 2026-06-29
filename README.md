# First-project

A Python starter project demonstrating proper error handling patterns.

## Error Handling Patterns

This project showcases how to handle errors cleanly in Python:

- **Custom exception hierarchy** (`src/exceptions.py`) — domain-specific exceptions that carry context instead of generic `Exception` or bare strings.
- **Exception chaining** — `raise ... from exc` preserves the original cause so stack traces remain useful for debugging.
- **Fail fast with validation** — invalid inputs are caught early with clear messages (`src/config.py`, `src/file_processor.py`).
- **Retries with backoff** — transient network errors are retried before failing (`src/api_client.py`).
- **Structured top-level handling** — `main()` catches specific exception types, logs them, and returns proper exit codes (`src/main.py`).
- **No silently swallowed errors** — every `except` block either re-raises a meaningful exception or logs and returns an explicit error code.

## Setup

```bash
pip install -e ".[dev]"
```

## Run tests

```bash
pytest
```

## Usage

```bash
python -m src.main config.json input.csv output.csv
```
