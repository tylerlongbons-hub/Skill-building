import pytest

from day02 import letter_frequency


@pytest.mark.parametrize(
    "text, expected",
    [
        ("hello", {"h": 1, "e": 1, "l": 2, "o": 1}),
        ("Hihi", {"h": 2, "i": 2}),
        (".,3136", {}),
        ("", {}),
    ],
)
def test_letter_frequency(text, expected):
    assert letter_frequency(text) == expected
