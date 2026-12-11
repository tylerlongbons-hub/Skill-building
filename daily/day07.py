from pathlib import Path
import csv

from day05 import parse_amount


def load_csv_amounts(path: Path) -> tuple[list[float], int]:
    """Read a CSV with header date, category, description, amount.

    Parse the amount column with parse_amount from day05.
    Return (good_amounts, skipped_count).
    A missing file raises FileNotFoundError("File not found: {path}")
    """

    amounts: list[float] = []
    skipped = 0
    try:
        with open(path, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                raw_amount = row["amount"]
                if raw_amount is None:
                    skipped += 1
                    continue
                try:
                    amounts.append(parse_amount(raw_amount))
                except ValueError:
                    skipped += 1
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"File not found: {path}") from exc

    return (amounts, skipped)


if __name__ == "__main__":
    file = Path(__file__).parent / "test.csv"
    result = load_csv_amounts(file)
    print(result)
