import unittest
from decimal import Decimal

from src.payment_rules import validate_payment


class ValidatePaymentTests(unittest.TestCase):
    def test_accepts_supported_payment_types(self):
        for payment_type in ("domestic", "international"):
            with self.subTest(payment_type=payment_type):
                result = validate_payment(Decimal("10.00"), payment_type)

                self.assertIsNone(result)

    def test_amount_must_be_a_decimal(self):
        for amount in (10, 10.0, "10.00", None, True):
            with self.subTest(amount=amount):
                with self.assertRaises(TypeError):
                    validate_payment(amount, "domestic")

    def test_amount_must_be_greater_than_zero(self):
        for amount in (Decimal("0"), Decimal("-0.01")):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    validate_payment(amount, "domestic")

    def test_payment_type_must_be_supported(self):
        for payment_type in ("", "crypto", "Domestic"):
            with self.subTest(payment_type=payment_type):
                with self.assertRaises(ValueError):
                    validate_payment(Decimal("10.00"), payment_type)


if __name__ == "__main__":
    unittest.main()
