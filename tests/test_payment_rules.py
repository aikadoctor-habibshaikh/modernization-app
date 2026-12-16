import unittest
from decimal import Decimal, InvalidOperation, localcontext

from src.payment_rules import validate_payment


class ValidatePaymentTests(unittest.TestCase):
    def test_valid_payments(self):
        amounts = ("0.00001", "100", "999999.99", "1000000")
        for amount in map(Decimal, amounts):
            for payment_type in ("domestic", "international"):
                with self.subTest(amount=amount, payment_type=payment_type):
                    self.assertIsNone(validate_payment(amount, payment_type))

    def test_amount_above_maximum(self):
        for amount in (Decimal("1000000.01"), Decimal("1E+100")):
            for payment_type in ("domestic", "international"):
                with self.subTest(amount=amount, payment_type=payment_type):
                    with self.assertRaisesRegex(ValueError, "amount must not exceed 1000000"):
                        validate_payment(amount, payment_type)

    def test_invalid_amount_types(self):
        for amount in (None, True, 1, 1.0, "1"):
            with self.subTest(amount=amount):
                with self.assertRaises(TypeError):
                    validate_payment(amount, "domestic")

    def test_non_positive_and_non_finite_amounts(self):
        amounts = ("0", "-0", "-1", "Infinity", "-Infinity", "NaN", "sNaN")
        for trap in (True, False):
            with localcontext() as context:
                context.traps[InvalidOperation] = trap
                for amount in amounts:
                    with self.subTest(amount=amount, invalid_operation_trap=trap):
                        with self.assertRaises(ValueError):
                            validate_payment(Decimal(amount), "domestic")

    def test_unsupported_payment_types(self):
        for payment_type in ("", "Domestic", "other", None, 1, [], {}):
            with self.subTest(payment_type=payment_type):
                with self.assertRaises(ValueError):
                    validate_payment(Decimal("1"), payment_type)


if __name__ == "__main__":
    unittest.main()
