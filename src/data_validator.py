"""Data validation helpers."""

from __future__ import annotations

import re
from typing import Any


def is_valid_email(email: str) -> bool:
    """Return True if *email* looks like a valid email address."""
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Return True if *url* looks like a valid HTTP(S) URL."""
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def is_positive_integer(value: Any) -> bool:
    """Return True if *value* is a positive integer."""
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def is_non_empty_string(value: Any) -> bool:
    """Return True if *value* is a non-empty string."""
    return isinstance(value, str) and len(value.strip()) > 0


def is_in_range(value: float, min_val: float, max_val: float) -> bool:
    """Return True if *value* is within [min_val, max_val].

    Raises:
        ValueError: If *min_val* > *max_val*.
    """
    if min_val > max_val:
        raise ValueError("min_val must be <= max_val")
    return min_val <= value <= max_val


def validate_password(password: str) -> list[str]:
    """Return a list of problems with *password*, or an empty list if valid.

    Rules: >= 8 chars, at least one uppercase, one lowercase, one digit,
    one special character.
    """
    errors: list[str] = []
    if len(password) < 8:
        errors.append("Password must be at least 8 characters long")
    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain at least one uppercase letter")
    if not re.search(r"[a-z]", password):
        errors.append("Password must contain at least one lowercase letter")
    if not re.search(r"\d", password):
        errors.append("Password must contain at least one digit")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        errors.append("Password must contain at least one special character")
    return errors
