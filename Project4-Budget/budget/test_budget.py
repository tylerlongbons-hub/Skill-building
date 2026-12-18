import pytest
import re

from pathlib import Path
from budget.models import Expense, Budget
from budget.loader import load_limits

HEADER = "category,limit\n"


@pytest.mark.parametrize(
    "content, expected",
    [
        (
            "Food, 200\nGas,$120\nFun,50\n,5\n",
            {"Food": 200.0, "Gas": 120.0, "Fun": 50.0},
        ),
        ("", {}),
    ],
)
def test_load_csv_amounts(tmp_path, content, expected):
    file = tmp_path / "data.csv"
    file.write_text(HEADER + content, encoding="utf-8")
    assert load_limits(file) == expected


@pytest.mark.parametrize(
    "content",
    [
        ("Food,-200"),
        ("Food,abc"),
        ("Food,"),
        ("Food,\nGas,$120"),
        ("Food,$$25.0\nGas,$120"),
    ],
)
def test_load_csv_bad_amounts(tmp_path, content):
    file = tmp_path / "data.csv"
    file.write_text(HEADER + content, encoding="utf-8")
    with pytest.raises(ValueError):
        load_limits(file)


def test_file_not_found_error(tmp_path: Path):
    missing = tmp_path / "nope.csv"
    with pytest.raises(
        FileNotFoundError, match=re.escape(f"File not found: {missing}")
    ):
        load_limits(missing)


def test_text_is_not_changed(tmp_path: Path):
    contents = HEADER + "Food,$200\nFun,$150\nGas,$160.0 \n"

    file = tmp_path / "data.csv"
    file.write_text(contents, encoding="utf-8")
    load_limits(file)
    assert file.read_text(encoding="utf-8") == contents


@pytest.fixture
def budget():
    return Budget({"Food": 200.0, "Gas": 120.0, "Fun": 50.0, "Other": 0.0})


@pytest.fixture
def budget_with_expenses():
    budget = Budget({"Food": 200.0, "Gas": 120.0, "Fun": 50.0})
    budget.add(Expense("2026-12-01", "Food", "Lunch", 6.5))
    budget.add(Expense("2026-12-01", "Gas", "", 60.0))
    budget.add(Expense("2026-12-10", "Gas", "", 60.0))
    budget.add(Expense("2026-12-01", "Fun", "Avs", 150.0))
    budget.add(Expense("2026-12-10", "Fun", "Snowboarding", 100.0))
    return budget


def test_budget(budget):
    assert budget.limits == {"food": 200.0, "gas": 120.0, "fun": 50.0, "other": 0.0}
    assert budget.expenses == []


def test_budget_error():
    with pytest.raises(ValueError):
        Budget({"Food": 200.0, "Gas": 120.0, "Fun": -50.0})


def test_budget_add(budget):
    budget.add(Expense("2026-12-01", "Food", "Lunch", 6.5))
    budget.add(Expense("2026-12-01", "Gas", "", 60.0))
    assert budget.expenses == [
        Expense(date="2026-12-01", category="food", description="Lunch", amount=6.5),
        Expense(date="2026-12-01", category="gas", description="", amount=60.0),
    ]


def test_budget_add_no_category(budget):
    with pytest.raises(ValueError):
        budget.add(Expense("2026-12-01", "Health", "Lunch", 6.5))


@pytest.mark.parametrize(
    "category, expected", [("Food", 6.5), ("gas", 120.0), ("fun", 250.0)]
)
def test_spent(budget_with_expenses, category, expected):
    assert budget_with_expenses.spent(category) == expected


@pytest.mark.parametrize(
    "category, expected", [("Food", 193.5), ("gas", 0.0), ("fun", -200.0)]
)
def test_remaining(budget_with_expenses, category, expected):
    assert budget_with_expenses.remaining(category) == expected


def test_over_budget(budget_with_expenses):
    assert budget_with_expenses.over_budget() == ["fun"]


def test_multiple_over_budget(budget_with_expenses):
    budget_with_expenses.add(Expense("2026-12-10", "Gas", "", 60.0))
    assert budget_with_expenses.over_budget() == ["fun", "gas"]


def test_no_over_budget(budget):
    assert budget.over_budget() == []
