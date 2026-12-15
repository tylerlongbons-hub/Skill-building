import pytest
from day08 import Expense


@pytest.fixture
def expense():
    return Expense("2026-12-01", "Food", "Lunch", 10.0)


def test_expense_constructor(expense):
    assert expense.date == "2026-12-01"
    assert expense.category == "Food"
    assert expense.description == "Lunch"
    assert expense.amount == 10.0


def test_expense_constructor_edge():
    expense = Expense("2026-12-01", "Food", "Lunch", 0.00)
    assert expense.date == "2026-12-01"
    assert expense.category == "Food"
    assert expense.description == "Lunch"
    assert expense.amount == 0.00


def test_expense_constructor_Fail():
    with pytest.raises(ValueError):
        Expense("2026-12-01", "Food", "Lunch", -10.0)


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
