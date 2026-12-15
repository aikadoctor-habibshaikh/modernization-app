from decimal import Decimal


SUPPORTED_TYPES = {"domestic", "international"}


def validate_payment(amount: Decimal, payment_type: str) -> None:
    if not isinstance(amount, Decimal):
        raise TypeError("amount must be Decimal")
    if amount <= Decimal("0"):
        raise ValueError("amount must be greater than zero")
    if payment_type not in SUPPORTED_TYPES:
        raise ValueError("unsupported payment type")
