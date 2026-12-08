import pytest
import re

from day05 import parse_amount, parse_all


@pytest.mark.parametrize(
    "amount, expected",
    [
        ("$5.2", 5.2),
        ("3", 3.0),
        ("1.0", 1.0),
        ("$2", 2),
        ("100.0", 100.0),
        ("32 ", 32.0),
        ("$21 ", 21.0),
    ],
)
def test_parse_amount(amount, expected):
    assert parse_amount(amount) == expected


def test_parse_amount_no_value_change():
    text: str = "$5.2"
    parse_amount(text)
    assert text == "$5.2"


@pytest.mark.parametrize(
    "amount, expected",
    [
        ("abc", "Invalid amount: 'abc'"),
        ("-3", "Amount can't be negative: '-3'"),
        ("3.4$", "Invalid amount: '3.4$'"),
        ("", "Invalid amount: ''"),
    ],
)
def test_parse_amount_error(amount, expected):
    with pytest.raises(ValueError, match=re.escape(expected)):
        parse_amount(amount)


@pytest.mark.parametrize(
    "items, expected",
    [
        (["1", "$2", "2.5", "$3.0", "4 "], ([1.0, 2.0, 2.5, 3.0, 4.0], 0)),
        (["1", "$2", "2.5$", "4", "-2"], ([1.0, 2.0, 4.0], 2)),
        (["-1", "abx"], ([], 2)),
        (["$2.5", "abc", "-1", "43$", "1.3 "], ([2.5, 1.3], 3)),
        ([], ([], 0)),
    ],
)
def test_parse_all(items, expected):
    assert parse_all(items) == expected


def test_parse_all_items_dont_change():
    items = ["2", "-1", "4.2", "$5"]
    parse_all(items)
    assert items == ["2", "-1", "4.2", "$5"]
