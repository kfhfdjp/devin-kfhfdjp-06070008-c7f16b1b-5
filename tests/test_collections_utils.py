"""Tests for the collections_utils module."""

import pytest

from src.collections_utils import (
    chunk,
    deep_merge,
    flatten,
    group_by,
    invert_dict,
    unique_ordered,
)


class TestFlatten:
    def test_flat_list(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_list(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, ["a", [True]]]) == [1, "a", True]


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError, match="at least 1"):
            chunk([1, 2], 0)


class TestUniqueOrdered:
    def test_basic(self):
        assert unique_ordered([1, 2, 3, 2, 1]) == [1, 2, 3]

    def test_all_same(self):
        assert unique_ordered([5, 5, 5]) == [5]

    def test_already_unique(self):
        assert unique_ordered([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert unique_ordered([]) == []

    def test_strings(self):
        assert unique_ordered(["a", "b", "a", "c"]) == ["a", "b", "c"]


class TestDeepMerge:
    def test_flat(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested(self):
        base = {"a": {"x": 1, "y": 2}}
        override = {"a": {"y": 3, "z": 4}}
        assert deep_merge(base, override) == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_override_dict_with_scalar(self):
        assert deep_merge({"a": {"x": 1}}, {"a": 5}) == {"a": 5}

    def test_empty_override(self):
        assert deep_merge({"a": 1}, {}) == {"a": 1}


class TestInvertDict:
    def test_basic(self):
        result = invert_dict({"a": 1, "b": 2, "c": 1})
        assert result == {1: ["a", "c"], 2: ["b"]}

    def test_all_unique(self):
        result = invert_dict({"x": 10, "y": 20})
        assert result == {10: ["x"], 20: ["y"]}

    def test_empty(self):
        assert invert_dict({}) == {}


class TestGroupBy:
    def test_group_by_length(self):
        result = group_by(["hi", "hey", "no", "yes"], len)
        assert result == {2: ["hi", "no"], 3: ["hey", "yes"]}

    def test_group_by_parity(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4]}

    def test_empty(self):
        assert group_by([], str) == {}
