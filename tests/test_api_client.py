"""Tests for the API client."""

import json
from unittest.mock import patch, MagicMock
from io import BytesIO

import pytest

from src.api_client import get_json, post_json
from src.exceptions import ConnectionError, ValidationError


def test_get_json_empty_url():
    with pytest.raises(ValidationError) as exc_info:
        get_json("")
    assert exc_info.value.field == "url"


def test_post_json_empty_url():
    with pytest.raises(ValidationError):
        post_json("", {"key": "value"})


def test_post_json_invalid_payload():
    with pytest.raises(ValidationError) as exc_info:
        post_json("https://example.com", "not a dict")
    assert exc_info.value.field == "payload"


@patch("src.api_client.urllib.request.urlopen")
def test_get_json_success(mock_urlopen):
    response = MagicMock()
    response.read.return_value = json.dumps({"status": "ok"}).encode()
    mock_urlopen.return_value = response

    result = get_json("https://api.example.com/data")
    assert result == {"status": "ok"}


@patch("src.api_client.urllib.request.urlopen")
def test_get_json_non_dict_response(mock_urlopen):
    response = MagicMock()
    response.read.return_value = json.dumps([1, 2, 3]).encode()
    mock_urlopen.return_value = response

    with pytest.raises(ValidationError) as exc_info:
        get_json("https://api.example.com/data")
    assert "expected a JSON object" in str(exc_info.value)


@patch("src.api_client.urllib.request.urlopen")
def test_get_json_connection_failure(mock_urlopen):
    mock_urlopen.side_effect = OSError("connection refused")

    with pytest.raises(ConnectionError) as exc_info:
        get_json("https://api.example.com/data")
    assert exc_info.value.cause is not None


@patch("src.api_client.urllib.request.urlopen")
def test_post_json_success(mock_urlopen):
    response = MagicMock()
    response.read.return_value = json.dumps({"id": 42}).encode()
    mock_urlopen.return_value = response

    result = post_json("https://api.example.com/items", {"name": "test"})
    assert result == {"id": 42}


@patch("src.api_client.urllib.request.urlopen")
def test_post_json_connection_failure(mock_urlopen):
    mock_urlopen.side_effect = OSError("timeout")

    with pytest.raises(ConnectionError):
        post_json("https://api.example.com/items", {"name": "test"})
