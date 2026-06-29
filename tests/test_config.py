"""Tests for configuration loading."""

import json
import os
import tempfile

import pytest

from src.config import load_config
from src.exceptions import ConfigError, FileProcessingError


@pytest.fixture
def valid_config(tmp_path):
    path = tmp_path / "config.json"
    path.write_text(json.dumps({
        "app_name": "test-app",
        "version": "1.0.0",
        "required_fields": ["name", "email"],
    }))
    return str(path)


@pytest.fixture
def invalid_json(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{not valid json")
    return str(path)


@pytest.fixture
def missing_keys_config(tmp_path):
    path = tmp_path / "incomplete.json"
    path.write_text(json.dumps({"app_name": "test"}))
    return str(path)


def test_load_valid_config(valid_config):
    config = load_config(valid_config)
    assert config["app_name"] == "test-app"
    assert config["version"] == "1.0.0"


def test_load_missing_file():
    with pytest.raises(FileProcessingError) as exc_info:
        load_config("/nonexistent/config.json")
    assert exc_info.value.operation == "read"


def test_load_invalid_json(invalid_json):
    with pytest.raises(FileProcessingError) as exc_info:
        load_config(invalid_json)
    assert exc_info.value.operation == "parse"
    assert exc_info.value.cause is not None


def test_load_missing_required_key(missing_keys_config):
    with pytest.raises(ConfigError) as exc_info:
        load_config(missing_keys_config)
    assert exc_info.value.key == "version"


def test_load_empty_value(tmp_path):
    path = tmp_path / "empty_val.json"
    path.write_text(json.dumps({"app_name": "", "version": "1.0"}))
    with pytest.raises(ConfigError) as exc_info:
        load_config(str(path))
    assert "must not be empty" in str(exc_info.value)


def test_load_non_dict_json(tmp_path):
    path = tmp_path / "list.json"
    path.write_text(json.dumps([1, 2, 3]))
    with pytest.raises(FileProcessingError) as exc_info:
        load_config(str(path))
    assert exc_info.value.operation == "parse"
