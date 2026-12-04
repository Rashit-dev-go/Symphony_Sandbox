import unittest

from calculator import calculate


class CalculatorTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate(2, "+", 3), 5)

    def test_subtraction(self):
        self.assertEqual(calculate(2, "-", 5), -3)

    def test_multiplication(self):
        self.assertEqual(calculate(-2, "*", 1.5), -3)

    def test_division(self):
        self.assertEqual(calculate(7, "/", 2), 3.5)

    def test_division_by_zero(self):
        for zero in (0.0, -0.0):
            with self.subTest(zero=zero):
                with self.assertRaisesRegex(ZeroDivisionError, "Деление на ноль"):
                    calculate(1, "/", zero)
