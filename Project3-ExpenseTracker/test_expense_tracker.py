import pytest
import re
from pathlib import Path
from expense_tracker import load_expenses

"""
Functions:
load_expenses
    - valid row
    - missing field skipped
    - missing field raises exception
    - parse negative values
total_by_category
    - valid category
    - invalid category
    - case sensitivty 
    - missing values?
    - empty list
    - negative
monthly_total
    - valid month
    - invalid month
    - empty
    - negative
    - missing fields?
largest_expense
    - valid expenses
    - missing expense
    - missing field
    - empty expenses

"""

HEADER = "date,category,description,amount\n"


@pytest.mark.parametrize(
    "content, expected",
    [
        (
            "2026-12-01,Food,Lunch, $6.5\n",
            (
                [
                    {
                        "date": "2026-12-01",
                        "category": "Food",
                        "description": "Lunch",
                        "amount": 6.5,
                    }
                ],
                0,
            ),
        ),
        ("2026-12-01,Food,Lunch,\n", ([], 1)),
        ("2026-12-01,Food,Lunch\n", ([], 1)),
        ("2026-12-01,,Lunch,5\n", ([], 1)),
        ("2026-12-01,Lunch,5\n", ([], 1)),
        ("2026-12-01,Food,Lunch,-5\n", ([], 1)),
        ("2026-12-01,Food,Lunch,abc\n", ([], 1)),
        ("2026-12-01,Food,Lunch,$$5\n", ([], 1)),
        ("2026-13-01,Food,Lunch,5\n", ([], 1)),
        ("2026-02-30,Food,Lunch,5\n", ([], 1)),
        ("12/26/2026,Food,Lunch,5\n", ([], 1)),
        ("not-a-date,Food,Lunch,5\n", ([], 1)),
    ],
)
def test_load_expenses(tmp_path, content, expected):
    file = tmp_path / "test.csv"
    file.write_text(HEADER + content, encoding="utf-8")
    assert load_expenses(file) == expected


def test_file_not_found_error(tmp_path: Path):
    missing = tmp_path / "nope.csv"
    with pytest.raises(
        FileNotFoundError, match=re.escape(f"File not found: {missing}")
    ):
        load_expenses(missing)
