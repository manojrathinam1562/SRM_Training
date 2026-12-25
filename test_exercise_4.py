"""Tests for Exercise 4. Run:   python -m unittest -v test_exercise_4"""
import unittest

from Exercise_4_Buggy_Discount import discounted_total


class TestDiscountedTotal(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(discounted_total([(1, 1000), (2, 200)], 0), 1400.0)

    def test_ten_percent_discount(self):
        self.assertEqual(discounted_total([(1, 1000), (2, 200)], 10), 1260.0)

    def test_single_line_half_price(self):
        self.assertEqual(discounted_total([(3, 100)], 50), 150.0)
