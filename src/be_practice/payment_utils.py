# fun idsByStatus(payments: List<Payment>, status: String, minAmount: Long = 0): List<String> =
#     payments.filter { it.status == status && it.amount >= minAmount }.map { it.id }

# fun totalByStatus(payments: List<Payment>): Map<String, Long> =
#     payments.groupBy { it.status }.mapValues { (_, items) -> items.sumOf { it.amount } }

# fun totalFees(payments: List<Payment>, defaultFee: Long = 10): Long =
#     payments.sumOf { it.fee ?: defaultFee }

# fun findPayment(payments: List<Payment>, id: String): Payment? =
#     payments.find { it.id == id }

from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    APPROVED = "approved"
    PENDING = "pending"
    REJECTED = "rejected"


@dataclass
class Payment:
    id: str
    fee: int | None
    amount: int
    status: Status


def ids_by_status(
    payments: list[Payment], status: Status, *, min_amount: float = 0
) -> list[str]:
    return [
        item.id
        for item in payments
        if item.status == status and item.amount >= min_amount
    ]


def total_by_status(payments: list[Payment]) -> dict[str, int]:
    totals = {}
    for item in payments:
        totals[item.status.name] = totals.get(item.status.name, 0) + item.amount
    return totals


def total_fees(payments: list[Payment], *, default_fee: int = 10) -> int:
    return sum(get_fee(item, default_fee) for item in payments)


def get_fee(item: Payment, default_fee: int) -> int:
    fee = default_fee if item.fee is None else item.fee
    return fee


def find_payment(payments: list[Payment], id: str) -> Payment | None:
    for item in payments:
        if item.id == id:
            return item
    return None


def parse_payments(list_item: list[dict]) -> list[Payment]:
    return [
        Payment(
            id=item["id"],
            amount=item["amount"],
            status=Status(item["status"]),
            fee=item["fee"],
        )
        for item in list_item
    ]


payments_raw = [
    {"id": "P1", "amount": 500, "status": "approved", "fee": None},
    {"id": "P2", "amount": 80, "status": "pending", "fee": 5},
    {"id": "P3", "amount": 300, "status": "approved", "fee": 0},
    {"id": "P4", "amount": 120, "status": "rejected", "fee": None},
]


def main() -> None:
    payments = parse_payments(payments_raw)

    print(ids_by_status(payments, Status("approved")))
    print(ids_by_status(payments, Status("approved"), min_amount=400))
    print(total_by_status(payments))
    print(total_fees(payments))
    print(total_fees(payments, default_fee=20))
    print(find_payment(payments, "P9"))


if __name__ == "__main__":
    main()
