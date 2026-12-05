#!/usr/bin/env python3
"""Tests using only the examples printed on the public puzzle pages."""

import unittest

from day01 import solve as day01
from day02 import solve as day02


DAY1_SAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


class PublicExamples(unittest.TestCase):
    def test_day1_public_example(self):
        self.assertEqual(day01(DAY1_SAMPLE), 186276)

    def test_day2_public_examples(self):
        self.assertEqual(day02("obbvb"), 16)
        self.assertEqual(day02("roygbv"), 11)
        self.assertEqual(day02("vbgyor"), 30)
        self.assertEqual(day02("vvvvvv"), 35)

    def test_day2_whitespace_and_empty_program(self):
        self.assertEqual(day02(" ob\nbv b "), 16)
        self.assertEqual(day02("\n"), 0)

    def test_bad_inputs_are_not_silently_accepted(self):
        with self.assertRaises(ValueError):
            day01("1\n1\n")
        with self.assertRaises(ValueError):
            day02("x")


if __name__ == "__main__":
    unittest.main()
