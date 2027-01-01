"""Tests for AgentOS-Deck doctor script."""

import unittest

from scripts.doctor import run_doctor


class TestDoctor(unittest.TestCase):
    def test_doctor_returns_expected_keys(self):
        rep = run_doctor()
        self.assertIn("platform", rep)
        self.assertIn("python", rep)
        self.assertIn("tools", rep)
        self.assertIsInstance(rep["tools"], dict)


if __name__ == "__main__":
    unittest.main()
