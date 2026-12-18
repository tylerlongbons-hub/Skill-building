from pathlib import Path
import csv
from datetime import date
from budget.parsing import parse_amount


def load_limits(path: Path) -> dict[str, float]:
    """Read csv and parse amount of each limit and skip roas with a blank category"""
    limits: dict[str, float] = {}
    try:
        with open(path, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if None in row.keys():
                    continue
                if row["category"] == "":
                    continue
                limits[row["category"]] = parse_amount(row["limit"])

    except FileNotFoundError as exc:
        raise FileNotFoundError(f"File not found: {path}") from exc

    return limits
