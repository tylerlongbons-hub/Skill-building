from dataclasses import dataclass
from datetime import date


@dataclass
class Expense:
    """Dataclass for expenses"""

    date: str
    category: str
    description: str
    amount: float

    def __post_init__(self) -> None:
        if self.amount < 0:
            raise ValueError(f"Invalid amount: {self.amount!r}")

    def is_in_month(self, year: int, month: int) -> bool:
        """Returns True or False based on if the expense is in the given month and year"""
        expense_date = date.fromisoformat(self.date)
        return expense_date.month == month and expense_date.year == year

    def category_key(self) -> str:
        """Return the category casefolded to normalize the category"""
        return self.category.casefold()


class Budget:
    """Budget class that sets the budget for various categories and checks how spending is going in comparison to the limits"""

    def __init__(self, limits: dict[str, float]) -> None:
        """Set up the limits and an empty list of expenses"""

        self.expenses = []
        self.limits = {}
        for category, limit in limits.items():
            if limit < 0:
                raise ValueError(f"Invalid limit: {limit!r}")
            self.limits[category.casefold()] = limit

    def add(self, expense: Expense) -> None:
        """Add expense to our expense list. If the expenses category has no limit, raise ValueError"""

        if expense.category.casefold() not in self.limits.keys():
            raise ValueError(f"Category {expense.category} has no limit.")
        expense.category = expense.category_key()
        self.expenses.append(expense)

    def spent(self, category: str) -> float:
        """Return the total spent in that category"""

        total: float = 0.0
        for expense in self.expenses:
            if expense.category.casefold() == category.casefold():
                total += expense.amount
        return total

    def remaining(self, category: str) -> float:
        """Return categories limit minus whats spent. It can go negative"""

        return self.limits[category.casefold()] - self.spent(category.casefold())

    def over_budget(self) -> list[str]:
        """Return sorted list of categories where spent is greater than the limit. Spending exactly the limit does not count as over"""

        over: list[str] = []
        for category in self.limits.keys():
            if self.remaining(category) < 0:
                over.append(category)

        return sorted(over)
