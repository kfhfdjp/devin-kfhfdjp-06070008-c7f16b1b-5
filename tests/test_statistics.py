"""Tests for the statistics module."""

import math

import pytest

from src.statistics import mean, median, mode, percentile, std_dev, variance


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single(self):
        assert mean([7]) == 7.0

    def test_floats(self):
        assert math.isclose(mean([1.5, 2.5]), 2.0)

    def test_empty(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([5]) == 5

    def test_already_sorted(self):
        assert median([10, 20, 30]) == 20

    def test_empty(self):
        with pytest.raises(ValueError, match="empty"):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == [2]

    def test_multiple_modes(self):
        assert mode([1, 1, 2, 2, 3]) == [1, 2]

    def test_all_same(self):
        assert mode([5, 5, 5]) == [5]

    def test_all_unique(self):
        assert mode([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        with pytest.raises(ValueError, match="empty"):
            mode([])


class TestVariance:
    def test_population_variance(self):
        result = variance([2, 4, 4, 4, 5, 5, 7, 9])
        assert math.isclose(result, 4.0)

    def test_sample_variance(self):
        result = variance([2, 4, 4, 4, 5, 5, 7, 9], population=False)
        assert math.isclose(result, 4.571428571428571)

    def test_zero_variance(self):
        assert variance([3, 3, 3]) == 0.0

    def test_empty(self):
        with pytest.raises(ValueError, match="empty"):
            variance([])

    def test_sample_single_element(self):
        with pytest.raises(ValueError, match="at least two"):
            variance([5], population=False)


class TestStdDev:
    def test_basic(self):
        result = std_dev([2, 4, 4, 4, 5, 5, 7, 9])
        assert math.isclose(result, 2.0)

    def test_sample(self):
        result = std_dev([2, 4, 4, 4, 5, 5, 7, 9], population=False)
        assert math.isclose(result, math.sqrt(4.571428571428571))


class TestPercentile:
    def test_median_as_p50(self):
        assert percentile([1, 2, 3, 4, 5], 50) == 3.0

    def test_p0(self):
        assert percentile([10, 20, 30], 0) == 10.0

    def test_p100(self):
        assert percentile([10, 20, 30], 100) == 30.0

    def test_interpolation(self):
        result = percentile([1, 2, 3, 4], 75)
        assert math.isclose(result, 3.25)

    def test_empty(self):
        with pytest.raises(ValueError, match="empty"):
            percentile([], 50)

    def test_out_of_range(self):
        with pytest.raises(ValueError, match="between 0 and 100"):
            percentile([1, 2, 3], 101)

    def test_negative_percentile(self):
        with pytest.raises(ValueError, match="between 0 and 100"):
            percentile([1, 2, 3], -1)
