from dataclasses import replace
from datetime import date

from .errors import ExpenseError, ExpenseNotFoundError, InvalidExpenseError
from .models import Category, Expense, parse_expense
from .repository import InMemoryExpenseRepository, total_spent


def main() -> None:
    day = date(2026, 12, 28)
    repo = InMemoryExpenseRepository()
    lunch = Expense(id="E1", amount=50_000, category=Category.FOOD, spent_on=day)
    repo.add(lunch)
    raw = {
        "id": "E2",
        "amount": 120_000,
        "category": "transport",
        "spent_on": "2026-12-28",
    }
    repo.add(parse_expense(raw))
    print(total_spent(repo))
    print(repo.get("E2").category.value)

    try:
        replace(lunch, amount=0)
    except InvalidExpenseError as e:
        print(e)

    try:
        parse_expense({**raw, "id": "E3", "category": "foood"})
    except InvalidExpenseError as e:
        print(e, "| cause:", type(e.__cause__).__name__)

    try:
        parse_expense({**raw, "id": "E6", "spent_on": "28/12/2026"})
    except InvalidExpenseError as e:
        print(e)

    try:
        repo.get("E9")
    except ExpenseNotFoundError as e:
        print(e, "| id:", e.expense_id)

    try:
        with repo.transaction():
            repo.add(Expense("E4", 30_000, Category.BILLS, day))
            repo.add(Expense("E5", -1, Category.BILLS, day))
    except ExpenseError as e:
        print("rolled back:", e)
    print(len(repo.list_all()))


if __name__ == "__main__":
    main()
