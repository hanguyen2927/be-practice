# fun idsByStatus(payments: List<Payment>, status: String, minAmount: Long = 0): List<String> =
#     payments.filter { it.status == status && it.amount >= minAmount }.map { it.id }

# fun totalByStatus(payments: List<Payment>): Map<String, Long> =
#     payments.groupBy { it.status }.mapValues { (_, items) -> items.sumOf { it.amount } }

# fun totalFees(payments: List<Payment>, defaultFee: Long = 10): Long =
#     payments.sumOf { it.fee ?: defaultFee }

# fun findPayment(payments: List<Payment>, id: String): Payment? =
#     payments.find { it.id == id }

from dataclasses import dataclass


@dataclass
class Payment:
    id: str
    fee: float | None
    amount: float
    status: str


def ids_by_status(
    payments: list[Payment], status: str, min_amount: float = 0
) -> list[str]:
    return [
        item.id
        for item in payments
        if item.status == status and item.amount > min_amount
    ]


def total_by_status(payments: list[Payment]) -> dict[str, float]:
    totals = {}
    for item in payments:
        totals[item.status] = totals.get(item.status, 0) + item.amount
    return totals


def total_fees(payments: list[Payment], default_fee: float = 10) -> float:
    return sum(getFee(item, default_fee) for item in payments)


def getFee(item: Payment, default_fee: float) -> float:
    fee = default_fee if item.fee is None else item.fee
    return fee


def find_payment(payments: list[Payment], id: str) -> Payment | None:
    for item in payments:
        if item.id == id:
            return item
    return None


def dict_to_list(list_item: list[dict]) -> list[Payment]:
    items = []
    for item in list_item:
        payment = Payment(
            id=item["id"], amount=item["amount"], status=item["status"], fee=item["fee"]
        )
        items.append(payment)
    return items


payments_raw = [
    {"id": "P1", "amount": 500, "status": "approved", "fee": None},
    {"id": "P2", "amount": 80, "status": "pending", "fee": 5},
    {"id": "P3", "amount": 300, "status": "approved", "fee": 0},
    {"id": "P4", "amount": 120, "status": "rejected", "fee": None},
]

payments = dict_to_list(payments_raw)

print(ids_by_status(payments, "approved"))
print(ids_by_status(payments, "approved", min_amount=400))
print(total_by_status(payments))
print(total_fees(payments))
print(total_fees(payments, default_fee=20))
print(find_payment(payments, "P9"))
