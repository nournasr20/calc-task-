
import unittest
from calc import calc


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(calc(5, 3, "+"), 8)

    def test_subtraction(self):
        self.assertEqual(calc(10, 4, "-"), 6)

    def test_multiplication(self):
        self.assertEqual(calc(5, 3, "*"), 15)

    def test_division(self):
        self.assertEqual(calc(10, 2, "/"), 5)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calc(10, 0, "/")

    def test_negative_numbers(self):
        self.assertEqual(calc(-5, 3, "+"), -2)

    def test_decimal_numbers(self):
        self.assertAlmostEqual(calc(1.5, 2.5, "+"), 4.0)

    def test_unsupported_operation(self):
        with self.assertRaises(ValueError):
            calc(5, 3, "%")


if __name__ == "__main__":
    unittest.main()
