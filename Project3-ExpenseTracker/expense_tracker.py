from pathlib import Path
import csv
from datetime import date


def load_expenses(path: Path) -> tuple[list[dict], int]:
    """Read expenses from a csv file and return (expenses, skipped_count).

    Raises FileNotFoundError(f"File not found: {path}") if missing.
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
                if None in row.keys():
                    skipped += 1
                    continue
                if None in row.values():
                    skipped += 1
                    continue
                expense = {key: value.strip() for key, value in row.items()}
                if expense["category"] == "":
                    skipped += 1
                    continue
                try:
                    date.fromisoformat(expense["date"])
                except ValueError:
                    skipped += 1
                    continue
                try:
                    clean_amount = parse_amount(expense["amount"])
                    expense["amount"] = clean_amount
                except ValueError:
                    skipped += 1
                    continue
                expenses.append(expense)

    except FileNotFoundError as exc:
        raise FileNotFoundError(f"File not found: {path}") from exc

    return (expenses, skipped)


def total_by_category(expenses: list[dict]) -> dict[str, float]:
    """Return total spent per category (case-insensitive, lowercased keys),
    rounded to 2 decimal places. Empty list returns {}"""

    totals = {}

    for expense in expenses:
        category = expense["category"].casefold()
        totals[category] = totals.get(category, 0) + expense["amount"]

    totals = {key: round(value, 2) for key, value in totals.items()}

    return totals


def monthly_total(expenses: list[dict], year: int, month: int) -> float:
    """Return total spent in the given year and month, rounded to 2 decimal places.
    Returns 0.0 if no expenses match"""

    total: float = 0.0
    for expense in expenses:
        d = date.fromisoformat(expense["date"])
        if d.year == year and d.month == month:
            total += expense["amount"]

    return round(total, 2)


def largest_expense(expenses: list[dict]) -> dict | None:
    """Return the expense dict with the highest amount, or None if empty."""

    return max(expenses, key=lambda expense: expense["amount"], default=None)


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


def main() -> None:
    """Load expenses.csv next to this file and print a summary"""

    year = 2026
    month = 12
    file = Path(__file__).parent / "expenses.csv"
    loaded_expensees = load_expenses(file)
    loaded = len(loaded_expensees[0])
    skipped = loaded_expensees[1]
    print(f"{'Expense Summary':<15}")
    print(f"-" * 15)
    print(f"{'loaded':<9}: {loaded:<9}")
    print(f"{'skipped':<9}: {skipped:<9}")
    print("")
    print(f"{'By Category:':<15}")
    category_totals = total_by_category(loaded_expensees[0])
    for key, val in category_totals.items():
        print(f"    {key:<15}   $ {val:<10.2f}")
    print("")
    dec_total = monthly_total(loaded_expensees[0], year, month)
    print(f"{'Dec 2026 total:':<20}  $ {dec_total:<10.2f}")
    print("")
    try:
        largest = largest_expense(loaded_expensees[0])
        print(
            f"Largest: {largest["description"]} ({largest["category"]}) on {largest["date"]} for ${largest["amount"]:<.2f}"
        )
    except TypeError:
        print("No largest expense")


if __name__ == "__main__":
    main()
