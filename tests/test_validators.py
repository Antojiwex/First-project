"""Unit tests for validators module."""

import pytest

from src.utils.validators import (
    is_strong_password,
    is_valid_date,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_email_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_valid_email_subdomain(self):
        assert is_valid_email("user@mail.example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_invalid_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty_string(self):
        assert is_valid_url("") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_url(123)


class TestIsValidPhone:
    def test_valid_ten_digits(self):
        assert is_valid_phone("1234567890") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+11234567890") is True

    def test_valid_with_dashes(self):
        assert is_valid_phone("123-456-7890") is True

    def test_valid_with_spaces(self):
        assert is_valid_phone("123 456 7890") is True

    def test_valid_with_parentheses(self):
        assert is_valid_phone("(123) 456-7890") is True

    def test_invalid_too_short(self):
        assert is_valid_phone("12345") is False

    def test_invalid_letters(self):
        assert is_valid_phone("123-abc-7890") is False

    def test_empty_string(self):
        assert is_valid_phone("") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_phone(123)


class TestIsStrongPassword:
    def test_strong_password(self):
        is_valid, issues = is_strong_password("Str0ng!Pass")
        assert is_valid is True
        assert issues == []

    def test_too_short(self):
        is_valid, issues = is_strong_password("Ab1!")
        assert is_valid is False
        assert "Must be at least 8 characters long" in issues

    def test_no_uppercase(self):
        is_valid, issues = is_strong_password("abcdefg1!")
        assert is_valid is False
        assert "Must contain at least one uppercase letter" in issues

    def test_no_lowercase(self):
        is_valid, issues = is_strong_password("ABCDEFG1!")
        assert is_valid is False
        assert "Must contain at least one lowercase letter" in issues

    def test_no_digit(self):
        is_valid, issues = is_strong_password("Abcdefgh!")
        assert is_valid is False
        assert "Must contain at least one digit" in issues

    def test_no_special(self):
        is_valid, issues = is_strong_password("Abcdefg1")
        assert is_valid is False
        assert "Must contain at least one special character" in issues

    def test_multiple_issues(self):
        is_valid, issues = is_strong_password("abc")
        assert is_valid is False
        assert len(issues) >= 3

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_strong_password(12345678)


class TestIsValidIP:
    def test_valid_ip(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_valid_all_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_valid_all_max(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_invalid_too_high(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_invalid_negative(self):
        assert is_valid_ip("-1.1.1.1") is False

    def test_invalid_too_few_parts(self):
        assert is_valid_ip("192.168.1") is False

    def test_invalid_too_many_parts(self):
        assert is_valid_ip("192.168.1.1.1") is False

    def test_invalid_leading_zeros(self):
        assert is_valid_ip("192.168.01.1") is False

    def test_invalid_non_numeric(self):
        assert is_valid_ip("abc.def.ghi.jkl") is False

    def test_empty_string(self):
        assert is_valid_ip("") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_ip(123)


class TestIsValidDate:
    def test_valid_date(self):
        assert is_valid_date("2024-01-15") is True

    def test_valid_leap_year(self):
        assert is_valid_date("2024-02-29") is True

    def test_invalid_non_leap_year_feb29(self):
        assert is_valid_date("2023-02-29") is False

    def test_invalid_month_13(self):
        assert is_valid_date("2024-13-01") is False

    def test_invalid_month_0(self):
        assert is_valid_date("2024-00-01") is False

    def test_invalid_day_0(self):
        assert is_valid_date("2024-01-00") is False

    def test_invalid_day_32(self):
        assert is_valid_date("2024-01-32") is False

    def test_invalid_format(self):
        assert is_valid_date("01-15-2024") is False

    def test_invalid_not_a_date(self):
        assert is_valid_date("not-a-date") is False

    def test_unsupported_format(self):
        assert is_valid_date("2024-01-15", fmt="DD/MM/YYYY") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_date(20240115)

    def test_century_leap_year(self):
        assert is_valid_date("2000-02-29") is True

    def test_century_non_leap_year(self):
        assert is_valid_date("1900-02-29") is False
