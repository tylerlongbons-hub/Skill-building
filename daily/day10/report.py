from .models import Expense
from .parsing import parse_amount


def main():
    exp1 = Expense("2026-12-01", "Food", "Lunch", 10.0)
    exp2 = Expense("2026-12-01", "Entertainment", "Avs", 150.0)

    print(f"{'Expenses':<10}")
    print("*" * 10)
    print()
    print(exp1)
    print(exp2)

    amount = parse_amount("$12.5")
    print(f"Parsed amount: {amount}")


if __name__ == "__main__":
    main()
