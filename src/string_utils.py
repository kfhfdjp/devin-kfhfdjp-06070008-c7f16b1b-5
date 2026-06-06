"""String manipulation utilities."""

from __future__ import annotations

import re


def reverse(s: str) -> str:
    """Return the reversed string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Return True if *s* reads the same forwards and backwards (case-insensitive,
    ignoring non-alphanumeric characters)."""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    return " ".join(word.capitalize() for word in s.split())


def count_vowels(s: str) -> int:
    """Return the number of vowels in *s*."""
    return sum(1 for ch in s.lower() if ch in "aeiou")


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate *s* to *max_length* characters, appending *suffix* if truncated.

    Raises:
        ValueError: If *max_length* is less than the length of *suffix*.
    """
    if max_length < len(suffix):
        raise ValueError("max_length must be >= length of suffix")
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def snake_to_camel(s: str) -> str:
    """Convert a snake_case string to camelCase."""
    parts = s.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def camel_to_snake(s: str) -> str:
    """Convert a camelCase string to snake_case."""
    result = re.sub(r"([A-Z])", r"_\1", s)
    return result.lower().lstrip("_")
