"""Tests for Exercise 7. Run: python -m unittest -v test_exercise_7"""
import unittest

from Exercise_7_Safe_Username import safe_username


class TestSafeUsername(unittest.TestCase):
    def test_valid_usernames(self):
        for username in ["alice", "Maya_123", "Z9x"]:
            self.assertTrue(safe_username(username), f"{username!r} must be accepted")

    def test_invalid_length(self):
        for username in ["ab", "a" * 21, "", "1ab"]:
            self.assertFalse(safe_username(username), f"{username!r} must be rejected")

    def test_invalid_characters(self):
        for username in ["alice!", "alice name", "alice-", "elena_\n", "élise"]:
            self.assertFalse(safe_username(username), f"{username!r} must be rejected")

    def test_non_string_input(self):
        for username in [None, 123, ["alice"], {"name": "alice"}]:
            self.assertFalse(safe_username(username), f"{username!r} must be rejected")
