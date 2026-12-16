import pytest
from day09 import Expense

# test two expenses with same values are equal
# test two expenses with diff valus are not equal
# test negative amount throws ValueError


@pytest.fixture
def expense():
    return Expense("2026-12-01", "Food", "Lunch", 10.0)


def test_repr(expense):
    assert (
        repr(expense)
        == "Expense(date='2026-12-01', category='Food', description='Lunch', amount=10.0)"
    )


def test_negative_expense():
    with pytest.raises(ValueError):
        Expense("2026-12-01", "Food", "Lunch", -10.0)


def test_two_expenses_are_equal():
    exp1 = Expense("2026-12-01", "Food", "Lunch", 10.0)
    exp2 = Expense("2026-12-01", "Food", "Lunch", 10.0)
    assert exp1 == exp2


def test_two_expenses_are_not_equal():
    exp1 = Expense("2026-12-01", "Food", "Lunch", 10.0)
    exp2 = Expense("2026-12-02", "Entertainment", "Avs", 150.0)
    assert exp1 != exp2


@pytest.mark.parametrize(
    "expense, expected",
    [
        (Expense("2026-12-01", "Food", "Lunch", 5.0), "food"),
        (Expense("2026-12-01", "FOOD", "Lunch", 5.0), "food"),
        (Expense("2026-12-01", "food", "Lunch", 5.0), "food"),
        (Expense("2026-12-01", "FoOD", "Lunch", 5.0), "food"),
    ],
)
def test_category_key(expense, expected):
    assert expense.category_key() == expected


@pytest.mark.parametrize(
    "expense, year, month, expected",
    [
        (Expense("2026-12-01", "Food", "Lunch", 5.0), 2026, 12, True),
        (Expense("2026-11-01", "FOOD", "Lunch", 5.0), 2026, 12, False),
        (Expense("2025-12-01", "food", "Lunch", 5.0), 2026, 12, False),
    ],
)
def test_is_in_month(expense, year, month, expected):
    assert expense.is_in_month(year, month) == expected
