#!/usr/bin/env python3
"""Public day-4 examples and repeating-instruction edge cases."""

import contextlib
import io
import random
import runpy
import sys
import unittest
from unittest import mock

from day04 import instruction_count, solve


PUBLIC_EXAMPLE = "rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???\n"


def brute_force(barcode):
    """Enumerate every instruction through the next period, for tiny inputs."""
    for period in range(1, len(barcode) + 1):
        for instruction in __import__("itertools").product("roygbv", repeat=period):
            printed = "".join(instruction[index % period] for index in range(len(barcode)))
            if all(known == "?" or known == actual for known, actual in zip(barcode, printed)):
                return period
    raise AssertionError("the full barcode is always a compatible instruction")


class PublicExample(unittest.TestCase):
    def test_each_barcode_minimum(self):
        expected = [3, 2, 5, 4, 1, 1]
        for barcode, minimum in zip(PUBLIC_EXAMPLE.splitlines(), expected):
            with self.subTest(barcode=barcode):
                self.assertEqual(instruction_count(barcode), minimum)

    def test_total_is_sixteen(self):
        self.assertEqual(solve(PUBLIC_EXAMPLE), 16)


class EdgeCases(unittest.TestCase):
    def test_repetition_may_be_truncated(self):
        self.assertEqual(instruction_count("ab".replace("a", "r").replace("b", "o")), 2)
        self.assertEqual(instruction_count("ror"), 2)
        self.assertEqual(instruction_count("ro"), 2)
        self.assertEqual(instruction_count("rr"), 1)

    def test_known_colors_must_agree_within_each_residue(self):
        self.assertEqual(instruction_count("rgbr"), 3)
        self.assertEqual(instruction_count("rgo"), 3)
        self.assertEqual(instruction_count("r?o"), 3)
        self.assertEqual(instruction_count("r??"), 1)

    def test_empty_input_and_bad_barcodes(self):
        self.assertEqual(solve(""), 0)
        for barcode in ("", "r o", "R?", "r\no"):
            with self.subTest(barcode=barcode), self.assertRaises(ValueError):
                instruction_count(barcode)
        with self.assertRaises(ValueError):
            solve("rgb\n\nroy")

    def test_tiny_barcodes_against_exhaustive_search(self):
        random_source = random.Random(4)
        for length in range(1, 5):
            for _ in range(40):
                barcode = "".join(random_source.choice("roy?") for _ in range(length))
                with self.subTest(barcode=barcode):
                    self.assertEqual(instruction_count(barcode), brute_force(barcode))

    def test_command_line_reads_barcodes_and_prints_the_total(self):
        stdin = io.StringIO(PUBLIC_EXAMPLE)
        stdout = io.StringIO()
        with mock.patch.object(sys, "stdin", stdin):
            with contextlib.redirect_stdout(stdout):
                runpy.run_path("day04.py", run_name="__main__")
        self.assertEqual(stdout.getvalue(), "16\n")


if __name__ == "__main__":
    unittest.main()
