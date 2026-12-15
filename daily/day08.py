from datetime import date


class Expense:
    """Class that holds Expense information"""

    def __init__(
        self, date: str, category: str, description: str, amount: float
    ) -> None:

        self.date = date
        self.category = category
        self.description = description
        if amount < 0:
            raise ValueError(f"Invalid amount: {amount!r}")
        self.amount = amount

    def is_in_month(self, year: int, month: int) -> bool:
        """Returns True or False based on if the expense is in the given month and year"""
        expense_date = date.fromisoformat(self.date)
        return expense_date.month == month and expense_date.year == year

    def category_key(self) -> str:
        """Return the category casefolded to normalize the category"""
        return self.category.casefold()
