from pathlib import Path
import csv
from datetime import date


def load_expenses(path: Path) -> tuple[list[dict], int]:
    """Read expenses from a csv file and return (expenses, skipped_count).

    Raises FileNotFoundError(f"File not found: {path}") id missing.
    Skips rows with missing trailing fields, a blank category an invalid
    YYYY-MM-DD date, or an invalid/negative amount (same rules as Day 5)
    optional single leading $, no negatives
    """
    skipped = 0
    expenses: list[dict] = []
    try:
        with open(path, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if None in row.values():
                    skipped += 1
                    continue
                expense = {key: value.strip() for key, value in row.items()}
                if "" in expense.values():
                    skipped += 1
                    continue
                try:
                    date.fromisoformat(expense["date"])
                except ValueError as exc:
                    skipped += 1
                    continue
                raw_amount = expense["amount"]
                if raw_amount is None:
                    skipped += 1
                    continue
                try:
                    clean_amount = parse_amount(raw_amount)
                    expense["amount"] = clean_amount
                except ValueError as exc:
                    skipped += 1
                    continue
                expenses.append(expense)

    except FileNotFoundError as exc:
        raise FileNotFoundError(f"File not found: {path}") from exc

    return (expenses, skipped)


def total_by_category(expenses: list[dict]) -> dict[str, float]:
    """Return total spent per category (case-insensitive, lowercased keys),
    rounder to 2 decimal places. Empty list returns {}"""

    pass


def monthly_total(expenses: list[dict], year: int, month: int) -> float:
    """Return total spent in the given year and month, rounder to 2 decimal places.
    Returns 0.0 if no expenses match"""

    pass


def largest_expense(expenses: list[dict]) -> dict | None:
    """Return the expense dict with the highest amount, or None if empty."""

    pass


def parse_amount(text: str) -> float:
    """
    Strip surrounding whitespace and one leading $ and return a float.
    If it is not a number raise exception
    """

    cleaned = text.strip().removeprefix("$")
    try:
        num = float(cleaned)
    except ValueError as err:
        raise ValueError(f"Invalid amount: {text!r}") from err
    if num < 0:
        raise ValueError(f"Amount can't be negative: {text!r}")
    return num


def parse_all(items: list[str]) -> tuple[list[float], int]:
    """Calls parse_amount on each item in the list and returns the list of parses and the amount of bad parses"""

    good: list[float] = []
    skipped: int = 0
    for item in items:
        try:
            num = parse_amount(item)
        except ValueError:
            skipped += 1
        else:
            good.append(num)

    return (good, skipped)


def main() -> None:
    """Load expneses.csv next to this file and print a summary"""

    file = Path(__file__).parent / "expenses.csv"
    print(load_expenses(file))


if __name__ == "__main__":
    main()
