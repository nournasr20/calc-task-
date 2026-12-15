import unittest

from calc import calc


class TestCalculator(unittest.TestCase):

    # Addition tests
    def test_addition_positive_numbers(self):
        self.assertEqual(calc(5, 3, "+"), 8)

    def test_addition_negative_numbers(self):
        self.assertEqual(calc(-5, -3, "+"), -8)

    def test_addition_positive_and_negative(self):
        self.assertEqual(calc(-5, 3, "+"), -2)

    def test_addition_with_zero(self):
        self.assertEqual(calc(5, 0, "+"), 5)

    def test_addition_decimal_numbers(self):
        self.assertAlmostEqual(calc(1.5, 2.5, "+"), 4.0)
if __name__ == "__main__":
    unittest.main()
