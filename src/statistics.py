"""Basic statistical functions."""

from __future__ import annotations

import math


def mean(data: list[float]) -> float:
    """Return the arithmetic mean of *data*.

    Raises:
        ValueError: If *data* is empty.
    """
    if not data:
        raise ValueError("Cannot compute mean of empty list")
    return sum(data) / len(data)


def median(data: list[float]) -> float:
    """Return the median of *data*.

    Raises:
        ValueError: If *data* is empty.
    """
    if not data:
        raise ValueError("Cannot compute median of empty list")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    return sorted_data[mid]


def mode(data: list[float]) -> list[float]:
    """Return the mode(s) of *data* (sorted).

    Raises:
        ValueError: If *data* is empty.
    """
    if not data:
        raise ValueError("Cannot compute mode of empty list")
    freq: dict[float, int] = {}
    for val in data:
        freq[val] = freq.get(val, 0) + 1
    max_count = max(freq.values())
    return sorted(k for k, v in freq.items() if v == max_count)


def variance(data: list[float], population: bool = True) -> float:
    """Return the variance of *data*.

    Args:
        population: If True, compute population variance; otherwise sample variance.

    Raises:
        ValueError: If *data* has fewer elements than required.
    """
    if not data:
        raise ValueError("Cannot compute variance of empty list")
    if not population and len(data) < 2:
        raise ValueError("Sample variance requires at least two data points")
    m = mean(data)
    squared_diffs = [(x - m) ** 2 for x in data]
    divisor = len(data) if population else (len(data) - 1)
    return sum(squared_diffs) / divisor


def std_dev(data: list[float], population: bool = True) -> float:
    """Return the standard deviation of *data*."""
    return math.sqrt(variance(data, population))


def percentile(data: list[float], p: float) -> float:
    """Return the *p*-th percentile (0-100) of *data* using linear interpolation.

    Raises:
        ValueError: If *data* is empty or *p* is out of range.
    """
    if not data:
        raise ValueError("Cannot compute percentile of empty list")
    if not 0 <= p <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_data = sorted(data)
    k = (p / 100) * (len(sorted_data) - 1)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return sorted_data[int(k)]
    return sorted_data[f] * (c - k) + sorted_data[c] * (k - f)
