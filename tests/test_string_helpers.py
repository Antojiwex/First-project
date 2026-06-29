"""Unit tests for string_helpers module."""

import pytest

from src.utils.string_helpers import (
    capitalize_words,
    count_words,
    is_palindrome,
    remove_duplicates,
    reverse_string,
    truncate,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty_string(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_with_spaces(self):
        assert reverse_string("hello world") == "dlrow olleh"

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            reverse_string(123)


class TestIsPalindrome:
    def test_basic_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar") is True

    def test_with_spaces(self):
        assert is_palindrome("nurses run") is True

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            is_palindrome(None)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation_with_suffix(self):
        assert truncate("hello world", 8) == "hello..."

    def test_truncation_max_equals_suffix_length(self):
        assert truncate("hello world", 3) == "hel"

    def test_truncation_max_less_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_custom_suffix(self):
        assert truncate("hello world", 7, suffix="~") == "hello ~"

    def test_empty_string(self):
        assert truncate("", 5) == ""

    def test_negative_max_length(self):
        with pytest.raises(ValueError):
            truncate("hello", -1)

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            truncate(123, 5)


class TestCountWords:
    def test_basic(self):
        assert count_words("hello world") == 2

    def test_single_word(self):
        assert count_words("hello") == 1

    def test_empty_string(self):
        assert count_words("") == 0

    def test_multiple_spaces(self):
        assert count_words("  hello   world  ") == 2

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            count_words(42)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty_string(self):
        assert capitalize_words("") == ""

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            capitalize_words(None)


class TestRemoveDuplicates:
    def test_basic(self):
        assert remove_duplicates("hello") == "helo"

    def test_no_duplicates(self):
        assert remove_duplicates("abc") == "abc"

    def test_all_same(self):
        assert remove_duplicates("aaaa") == "a"

    def test_empty_string(self):
        assert remove_duplicates("") == ""

    def test_preserves_order(self):
        assert remove_duplicates("abcabc") == "abc"

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            remove_duplicates(123)
