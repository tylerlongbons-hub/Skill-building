import pytest
from day03 import sort_by_length


@pytest.mark.parametrize("words, expected", [
    ([], []),
    (["Hello"], ["Hello"]),
    (["This", "is", "a", "test"], ["a", "is", "test", "This"]),
    (["Cat", "Bee", "Dog"], ["Bee", "Cat", "Dog"])
    ])
def test_sort_by_length(words, expected):
    assert sort_by_length(words) == expected

