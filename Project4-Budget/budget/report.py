from pathlib import Path
from budget.loader import load_limits
from budget.models import Expense, Budget


def main() -> None:
    """Load limits.csv and build a budget"""

    file = Path(__file__).parent.parent / "limits.csv"
    limits = load_limits(file)

    budget = Budget(limits)

    budget.add(Expense("2026-12-01", "Food", "Lunch", 6.5))
    budget.add(Expense("2026-12-01", "Gas", "", 60.0))
    budget.add(Expense("2026-12-01", "Fun", "Avs", 150.0))
    budget.add(Expense("2026-12-01", "Fun", "Snowboarding", 100.0))

    print(f'{"Category":<15} {"Spent":<8} {"Limit":<8} {"Left":<8}')

    for category, limit in limits.items():
        print(
            f"{category:<15} {budget.spent(category):<8.2f} {limit:<8.2f} {budget.remaining(category):<8.2f}"
        )

    over: list[str] = budget.over_budget()
    print(f"Over budget: {", ".join(over)}")


if __name__ == "__main__":
    main()
