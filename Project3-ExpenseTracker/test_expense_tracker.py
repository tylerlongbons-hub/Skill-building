import pytest
import re
from pathlib import Path
from expense_tracker import (
    load_expenses,
    total_by_category,
    monthly_total,
    largest_expense,
)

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
        (
            " 2026-12-01 , Food , Lunch , $6.5 \n",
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
        (
            "2026-12-01, Food ,Lunch, $6.5\n",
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
        (
            "2026-12-01, Food ,Lunch, $6.5\n2026-12-02, Food ,Dinner, $15\n",
            (
                [
                    {
                        "date": "2026-12-01",
                        "category": "Food",
                        "description": "Lunch",
                        "amount": 6.5,
                    },
                    {
                        "date": "2026-12-02",
                        "category": "Food",
                        "description": "Dinner",
                        "amount": 15.0,
                    },
                ],
                0,
            ),
        ),
        (
            "2026-12-01, Food ,Lunch, $6.5\n2026-12-02, Food ,Dinner, $15\n2026-12-01, Food ,Lunch, -6.5\n2026-12-02, Food ,Dinner, $$15\n",
            (
                [
                    {
                        "date": "2026-12-01",
                        "category": "Food",
                        "description": "Lunch",
                        "amount": 6.5,
                    },
                    {
                        "date": "2026-12-02",
                        "category": "Food",
                        "description": "Dinner",
                        "amount": 15.0,
                    },
                ],
                2,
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
        ("2026-12-01,Food,Lunch,5,5\n", ([], 1)),
        ("2026-12-01,Food,Lunch,$$5\n", ([], 1)),
        ('2026-12-01,"Food,Lunch",$5\n', ([], 1)),
        (
            "2026-12-01,Food,,5\n",
            (
                [
                    {
                        "date": "2026-12-01",
                        "category": "Food",
                        "description": "",
                        "amount": 5.0,
                    },
                ],
                0,
            ),
        ),
        (
            '2026-12-01,"Food,Out",Lunch,$5\n',
            (
                [
                    {
                        "date": "2026-12-01",
                        "category": "Food,Out",
                        "description": "Lunch",
                        "amount": 5.0,
                    },
                ],
                0,
            ),
        ),
        ("", ([], 0)),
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


@pytest.mark.parametrize(
    "content, expected",
    [
        ([], {}),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
            ],
            {"food": 5.0},
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "FOOD",
                    "description": "Lunch",
                    "amount": 5.0,
                },
            ],
            {"food": 5.0},
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
                {
                    "date": "2026-12-02",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 15.0,
                },
            ],
            {"food": 20.0},
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.555,
                },
                {
                    "date": "2026-12-02",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 15.333,
                },
            ],
            {"food": 20.89},
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.555,
                },
                {
                    "date": "2026-12-02",
                    "category": "FOOD",
                    "description": "Lunch",
                    "amount": 15.333,
                },
            ],
            {"food": 20.89},
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
                {
                    "date": "2026-12-02",
                    "category": "Entertainment",
                    "description": "Lunch",
                    "amount": 15.0,
                },
            ],
            {"food": 5.0, "entertainment": 15.0},
        ),
    ],
)
def test_total_by_category(content, expected):
    assert total_by_category(content) == expected


def test_no_mutation_total_by_category():
    content = [
        {
            "date": "2026-12-01",
            "category": "Food",
            "description": "Lunch",
            "amount": 5.0,
        },
    ]
    total_by_category(content)
    assert content == [
        {
            "date": "2026-12-01",
            "category": "Food",
            "description": "Lunch",
            "amount": 5.0,
        },
    ]


@pytest.mark.parametrize(
    "content, year, month, expected",
    [
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
            ],
            2026,
            12,
            5.0,
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
                {
                    "date": "2026-12-12",
                    "category": "Entertainment",
                    "description": "Avs",
                    "amount": 150.0,
                },
            ],
            2026,
            12,
            155.0,
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.333,
                },
                {
                    "date": "2026-12-12",
                    "category": "Entertainment",
                    "description": "Avs",
                    "amount": 150.555,
                },
            ],
            2026,
            12,
            155.89,
        ),
        (
            [
                {
                    "date": "2026-11-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
                {
                    "date": "2026-12-12",
                    "category": "Entertainment",
                    "description": "Avs",
                    "amount": 150.0,
                },
            ],
            2026,
            11,
            5.0,
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
                {
                    "date": "2025-12-12",
                    "category": "Entertainment",
                    "description": "Avs",
                    "amount": 150.0,
                },
            ],
            2026,
            12,
            5.0,
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
            ],
            2026,
            2,
            0.0,
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
            ],
            2024,
            12,
            0.0,
        ),
        (
            [],
            2024,
            12,
            0.0,
        ),
    ],
)
def test_monthly_total(content, year, month, expected):
    assert monthly_total(content, year, month) == expected


@pytest.mark.parametrize(
    "content, expected",
    [
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
                {
                    "date": "2025-12-12",
                    "category": "Entertainment",
                    "description": "Avs",
                    "amount": 150.0,
                },
            ],
            {
                "date": "2025-12-12",
                "category": "Entertainment",
                "description": "Avs",
                "amount": 150.0,
            },
        ),
        (
            [
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 5.0,
                },
                {
                    "date": "2025-12-12",
                    "category": "Entertainment",
                    "description": "Avs",
                    "amount": 150.0,
                },
                {
                    "date": "2026-12-01",
                    "category": "Food",
                    "description": "Lunch",
                    "amount": 15.0,
                },
            ],
            {
                "date": "2025-12-12",
                "category": "Entertainment",
                "description": "Avs",
                "amount": 150.0,
            },
        ),
        ([], None),
    ],
)
def test_largest_expense(content, expected):
    assert largest_expense(content) == expected
