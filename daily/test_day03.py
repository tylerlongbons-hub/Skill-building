import pytest
from day03 import sort_by_length


@pytest.mark.parametrize(
    "words, expected",
    [
        ([], []),
        (["Hello"], ["Hello"]),
        (["This", "is", "a", "test"], ["a", "is", "test", "This"]),
        (["cat", "Bee", "Dog"], ["Bee", "cat", "Dog"]),
        (["bb", "c"], ["c", "bb"]),
    ],
)
def test_sort_by_length(words, expected):
    assert sort_by_length(words) == expected


def test_list_doesnt_change():
    words = ["bb", "c"]
    sort_by_length(words)
    assert words == ["bb", "c"]
