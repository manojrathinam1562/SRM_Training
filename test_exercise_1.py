"""Tests for Exercise 1. Run:   python -m unittest -v test_exercise_1"""
import unittest

from Exercise_1_Suggestions import city_totals, gst_amount, is_valid_pin


class TestGst(unittest.TestCase):
    def test_default_rate_18(self):
        self.assertEqual(gst_amount(1000), 180.0)

    def test_other_rate_rounded(self):
        self.assertEqual(gst_amount(999.99, 5), 50.0)


class TestPin(unittest.TestCase):
    def test_valid_pin(self):
        self.assertTrue(is_valid_pin("600001"))

    def test_invalid_pins(self):
        for pin in ["060001", "60001", "6000a1", "6000011"]:
            self.assertFalse(is_valid_pin(pin), f"{pin} must not be accepted")


class TestCityTotals(unittest.TestCase):
    def test_totals(self):
        lines = [("Chennai", 1000), ("Bengaluru", 500), ("Chennai", 400)]
        self.assertEqual(city_totals(lines), {"Chennai": 1400, "Bengaluru": 500})

    def test_empty_list(self):
        self.assertEqual(city_totals([]), {})
