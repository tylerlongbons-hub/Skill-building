import pytest

from day10.parsing import parse_amount
from day10.models import Expense


@pytest.fixture
def expense():
    return Expense("2026-12-01", "Food", "Lunch", 10.0)


def test_parse_amount():
    assert parse_amount("$5.5") == 5.5


def test_repr(expense):
    assert (
        repr(expense)
        == "Expense(date='2026-12-01', category='Food', description='Lunch', amount=10.0)"
    )


def test_negative_Expense():
    with pytest.raises(ValueError):
        Expense("2026-12-01", "Food", "Lunhc", -5)
