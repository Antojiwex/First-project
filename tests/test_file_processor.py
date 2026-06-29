"""Tests for file processing utilities."""

import pytest

from src.exceptions import FileProcessingError, ValidationError
from src.file_processor import process_records, read_csv, write_csv


@pytest.fixture
def sample_csv(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text("name,email\nAlice,alice@example.com\nBob,bob@example.com\n")
    return str(path)


def test_read_csv_success(sample_csv):
    rows = read_csv(sample_csv)
    assert len(rows) == 2
    assert rows[0]["name"] == "Alice"


def test_read_csv_missing_file():
    with pytest.raises(FileProcessingError) as exc_info:
        read_csv("/does/not/exist.csv")
    assert exc_info.value.operation == "read"


def test_write_csv(tmp_path):
    out = str(tmp_path / "out.csv")
    rows = [{"a": "1", "b": "2"}]
    write_csv(out, rows, ["a", "b"])

    result = read_csv(out)
    assert result == rows


def test_write_csv_empty_fieldnames(tmp_path):
    with pytest.raises(ValidationError) as exc_info:
        write_csv(str(tmp_path / "x.csv"), [{"a": "1"}], [])
    assert exc_info.value.field == "fieldnames"


def test_write_csv_empty_rows(tmp_path):
    with pytest.raises(ValidationError) as exc_info:
        write_csv(str(tmp_path / "x.csv"), [], ["a"])
    assert exc_info.value.field == "rows"


def test_process_records_valid():
    records = [{"name": " Alice ", "email": "a@b.com"}]
    result = process_records(records, ["name", "email"])
    assert result[0]["name"] == "Alice"


def test_process_records_missing_field():
    records = [{"name": "Alice"}]
    with pytest.raises(ValidationError) as exc_info:
        process_records(records, ["name", "email"])
    assert "missing" in str(exc_info.value)


def test_process_records_empty_field():
    records = [{"name": "  ", "email": "a@b.com"}]
    with pytest.raises(ValidationError) as exc_info:
        process_records(records, ["name", "email"])
    assert "empty" in str(exc_info.value)
