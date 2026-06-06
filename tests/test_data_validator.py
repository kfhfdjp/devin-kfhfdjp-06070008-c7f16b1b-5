"""Tests for the data_validator module."""

import pytest

from src.data_validator import (
    is_in_range,
    is_non_empty_string,
    is_positive_integer,
    is_valid_email,
    is_valid_url,
    validate_password,
)


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@company.co.uk") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_empty(self):
        assert is_valid_email("") is False


class TestIsValidUrl:
    def test_http(self):
        assert is_valid_url("http://example.com") is True

    def test_https(self):
        assert is_valid_url("https://example.com/path?q=1") is True

    def test_missing_scheme(self):
        assert is_valid_url("example.com") is False

    def test_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty(self):
        assert is_valid_url("") is False


class TestIsPositiveInteger:
    def test_positive(self):
        assert is_positive_integer(5) is True

    def test_zero(self):
        assert is_positive_integer(0) is False

    def test_negative(self):
        assert is_positive_integer(-3) is False

    def test_float(self):
        assert is_positive_integer(1.5) is False

    def test_bool(self):
        assert is_positive_integer(True) is False

    def test_string(self):
        assert is_positive_integer("5") is False


class TestIsNonEmptyString:
    def test_valid(self):
        assert is_non_empty_string("hello") is True

    def test_whitespace_only(self):
        assert is_non_empty_string("   ") is False

    def test_empty(self):
        assert is_non_empty_string("") is False

    def test_non_string(self):
        assert is_non_empty_string(42) is False

    def test_none(self):
        assert is_non_empty_string(None) is False


class TestIsInRange:
    def test_within(self):
        assert is_in_range(5, 1, 10) is True

    def test_at_min(self):
        assert is_in_range(1, 1, 10) is True

    def test_at_max(self):
        assert is_in_range(10, 1, 10) is True

    def test_below(self):
        assert is_in_range(0, 1, 10) is False

    def test_above(self):
        assert is_in_range(11, 1, 10) is False

    def test_invalid_range(self):
        with pytest.raises(ValueError, match="min_val must be <= max_val"):
            is_in_range(5, 10, 1)


class TestValidatePassword:
    def test_strong_password(self):
        assert validate_password("Str0ng!Pass") == []

    def test_too_short(self):
        errors = validate_password("Ab1!")
        assert "at least 8 characters" in errors[0]

    def test_no_uppercase(self):
        errors = validate_password("lowercase1!")
        assert any("uppercase" in e for e in errors)

    def test_no_lowercase(self):
        errors = validate_password("UPPERCASE1!")
        assert any("lowercase" in e for e in errors)

    def test_no_digit(self):
        errors = validate_password("NoDigits!!")
        assert any("digit" in e for e in errors)

    def test_no_special(self):
        errors = validate_password("NoSpecial1")
        assert any("special" in e for e in errors)

    def test_multiple_violations(self):
        errors = validate_password("short")
        assert len(errors) >= 3
