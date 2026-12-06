#!/usr/bin/env python3
"""Public day-5 example and independent button-by-button checks."""

import contextlib
import io
import os
import runpy
import sys
import unittest
from unittest import mock

from day05 import apply_button, parse_buttons, reachable, solve


PUBLIC_BUTTONS = "[9] [*9] [/2] [1->9] [oct] [bksp]\n"
PUBLIC_VALUES = {
    0: (),
    1: (9, "oct", "bksp"),
    2: (9, "/2", "/2"),
    4: (9, "/2"),
    5: (9, "oct", "/2"),
    8: (9, "*9", "bksp"),
    9: (9,),
    11: (9, "oct"),
    13: (9, "oct", "oct"),
    36: (9, "/2", "*9"),
    40: (9, "*9", "/2"),
    49: (9, 9, "/2"),
    81: (9, "*9"),
    89: (9, "*9", "1->9"),
    99: (9, 9),
    119: (9, "oct", 9),
    121: (9, "*9", "oct"),
    143: (9, 9, "oct"),
    729: (9, "*9", "*9"),
    819: (9, "*9", 9),
    891: (9, 9, "*9"),
    999: (9, 9, 9),
}


class PublicExample(unittest.TestCase):
    def test_every_listed_method(self):
        for expected, method in PUBLIC_VALUES.items():
            with self.subTest(expected=expected, method=method):
                value = 0
                for button in method:
                    value = apply_button(value, str(button))
                self.assertEqual(value, expected)

    def test_exact_reachable_set_and_sum(self):
        values = reachable(parse_buttons(PUBLIC_BUTTONS))
        self.assertEqual(values, set(PUBLIC_VALUES))
        self.assertEqual(sum(values), 4268)
        self.assertEqual(solve(PUBLIC_BUTTONS), 4268)


class ButtonSemantics(unittest.TestCase):
    def test_append_replaces_initial_zero(self):
        self.assertEqual(apply_button(0, "3"), 3)
        self.assertEqual(apply_button(3, "3"), 33)
        self.assertEqual(apply_button(0, "12"), 12)
        self.assertEqual(apply_button(12, "34"), 1234)

    def test_arithmetic(self):
        self.assertEqual(apply_button(0, "*11"), 0)
        self.assertEqual(apply_button(123, "*11"), 1353)
        self.assertEqual(apply_button(118, "/7"), 16)
        self.assertEqual(apply_button(16, "/7"), 2)

    def test_replacement_and_octal(self):
        self.assertEqual(apply_button(101, "1->8"), 808)
        self.assertEqual(apply_button(0, "0->8"), 8)
        self.assertEqual(apply_button(123, "oct"), 173)
        self.assertEqual(apply_button(173, "oct"), 255)

    def test_backspace(self):
        self.assertEqual(apply_button(26, "bksp"), 2)
        self.assertEqual(apply_button(2, "bksp"), 0)
        self.assertEqual(apply_button(0, "bksp"), 0)

    def test_parser_rejects_non_buttons(self):
        for text in ("", "[9] nope", "[1-9]", "[1->2->3]"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_buttons(text)

    def test_zero_buttons_parse(self):
        self.assertEqual(parse_buttons("[0]"), ["0"])
        self.assertEqual(parse_buttons("[*0]"), ["*0"])
        self.assertEqual(parse_buttons("[00]"), ["00"])

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            apply_button(5, "/0")

    def test_press_limit_is_explicit(self):
        with self.assertRaises(ValueError):
            reachable(["9"], presses=4)


class CommandLine(unittest.TestCase):
    def test_reads_buttons_and_prints_sum(self):
        stdin = io.StringIO(PUBLIC_BUTTONS)
        stdout = io.StringIO()
        with mock.patch.object(sys, "stdin", stdin):
            with contextlib.redirect_stdout(stdout):
                runpy.run_path(os.path.join(os.path.dirname(__file__), "day05.py"), run_name="__main__")
        self.assertEqual(stdout.getvalue(), "4268\n")


if __name__ == "__main__":
    unittest.main()
