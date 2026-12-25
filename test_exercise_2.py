"""Characterization tests for Exercises 2 and 3: they pin down what the report does TODAY,
so that documenting or refactoring cannot change its results. Run:   python -m unittest -v test_exercise_2
"""
import subprocess
import sys
import unittest

from Exercise_2_Legacy_Report import city_report

EXPECTED_OUTPUT = "Chennai 2400\nHyderabad 1900\nBengaluru 1800\nTOTAL 6100\n"


class TestCityReport(unittest.TestCase):
    def test_rows_and_total(self):
        rows, total = city_report("order_lines.csv")
        self.assertEqual(rows, [("Chennai", 2400), ("Hyderabad", 1900), ("Bengaluru", 1800)])
        self.assertEqual(total, 6100)

    def test_printed_output_is_unchanged(self):
        result = subprocess.run([sys.executable, "Exercise_2_Legacy_Report.py"],
                                capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout, EXPECTED_OUTPUT)
