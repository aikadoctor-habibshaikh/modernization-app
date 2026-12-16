from decimal import Decimal


SUPPORTED_TYPES = {"domestic", "international"}
MAX_PAYMENT_AMOUNT = Decimal("1000000")


def validate_payment(amount: Decimal, payment_type: str) -> None:
    if not isinstance(amount, Decimal):
        raise TypeError("amount must be Decimal")
    if not amount.is_finite() or amount <= Decimal("0"):
        raise ValueError("amount must be greater than zero")
    if amount > MAX_PAYMENT_AMOUNT:
        raise ValueError(f"amount must not exceed {MAX_PAYMENT_AMOUNT}")
    if not isinstance(payment_type, str) or payment_type not in SUPPORTED_TYPES:
        raise ValueError("unsupported payment type")
