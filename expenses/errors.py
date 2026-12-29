class ExpenseError(Exception):
    """Base class for all errors in this app."""


class InvalidExpenseError(ExpenseError):
    """Raised when an expense breaks a validation rule."""


class ExpenseNotFoundError(ExpenseError):
    def __init__(self, expense_id: str) -> None:
        super().__init__(f"Expense  {expense_id!r} not found")
        self.expense_id = expense_id
