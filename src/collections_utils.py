"""Utilities for working with collections (lists, dicts, sets)."""

from __future__ import annotations

from typing import Any, TypeVar

T = TypeVar("T")


def flatten(nested: list[Any]) -> list[Any]:
    """Recursively flatten a nested list."""
    result: list[Any] = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: list[T], size: int) -> list[list[T]]:
    """Split *lst* into chunks of at most *size* elements.

    Raises:
        ValueError: If *size* < 1.
    """
    if size < 1:
        raise ValueError("Chunk size must be at least 1")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique_ordered(lst: list[T]) -> list[T]:
    """Return a list of unique elements preserving first-occurrence order."""
    seen: set[Any] = set()
    result: list[T] = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    """Recursively merge *override* into *base* (returns a new dict)."""
    merged = dict(base)
    for key, value in override.items():
        if (
            key in merged
            and isinstance(merged[key], dict)
            and isinstance(value, dict)
        ):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def invert_dict(d: dict[str, Any]) -> dict[Any, list[str]]:
    """Invert a dict so values become keys mapped to lists of original keys."""
    inverted: dict[Any, list[str]] = {}
    for key, value in d.items():
        inverted.setdefault(value, []).append(key)
    return inverted


def group_by(items: list[T], key_fn: Any) -> dict[Any, list[T]]:
    """Group items by the result of *key_fn*."""
    groups: dict[Any, list[T]] = {}
    for item in items:
        k = key_fn(item)
        groups.setdefault(k, []).append(item)
    return groups
