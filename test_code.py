import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
        ([2, 2, 1, 1], [1, 1, 2, 2]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_sorts_in_place():
    values = [3, 1, 2]

    result = bubble_sort(values)

    assert result is values


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, 0),
        (1, 1),
        (2, 5),
        (5, 55),
        (10, 385),
    ],
)
def test_sum_of_squares(n, expected):
    assert sum_of_squares(n) == expected
