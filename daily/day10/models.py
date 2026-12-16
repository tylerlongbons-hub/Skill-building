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
