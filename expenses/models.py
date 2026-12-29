from dataclasses import dataclass
from datetime import date
from enum import Enum

from .errors import InvalidExpenseError


class Category(Enum):
    FOOD = "food"
    TRANSPORT = "transport"
    BILLS = "bills"


@dataclass(frozen=True)
class Expense:
    id: str
    spent_on: date
    amount: int
    category: Category
    note: str = ""

    def __post_init__(self) -> None:
        if not self.id.strip():
            raise InvalidExpenseError("id must not be blank")
        if not isinstance(self.amount, int):
            raise InvalidExpenseError("amount must be integer")
        if self.amount <= 0:
            raise InvalidExpenseError("amount must be positive")
        if self.spent_on > date.today():
            raise InvalidExpenseError("day should be less than today")


def parse_expense(raw: dict) -> Expense:
    amount = raw["amount"]
    raw_note = raw.get("note")
    note = "" if raw_note is None else raw_note
    try:
        category_raw = raw["category"]
        category = Category(category_raw)
    except ValueError:
        raise InvalidExpenseError(f"unknown category: {category_raw}")
    spent_time = raw["spent_on"]
    date_time = date.fromisoformat(spent_time)
    return Expense(
        id=raw["id"],
        spent_on=date_time,
        note=note,
        amount=amount,
        category=category,
    )
