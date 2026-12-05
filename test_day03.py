#!/usr/bin/env python3
"""All public day-3 examples, plus parser and geometry edge cases."""

import unittest

from day03 import solve


ONE_SQUARE = [
    "#...#\n.....\n.....\n.....\n#...#",
    ".#..#\n.....\n.....\n.#..#\n.....",
    ".....\n.....\n.##..\n.##..\n.....",
    "#.###\n.##.#\n##.##\n.#.#.\n.##.#",
]

TWO_SQUARES = [
    "#..#\n.##.\n.##.\n#..#",
    "#...#\n.....\n..#.#\n.....\n#.#.#",
    "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#",
    ".##..\n.##.#\n.....\n#.##.\n..##.",
]


class PublicExamples(unittest.TestCase):
    def test_each_one_square_map(self):
        for example in ONE_SQUARE:
            with self.subTest(example=example):
                self.assertEqual(solve(example), 1)

    def test_each_two_square_map(self):
        for example in TWO_SQUARES:
            with self.subTest(example=example):
                self.assertEqual(solve(example), 2)

    def test_four_small_and_one_large_square(self):
        self.assertEqual(solve("#.#.#\n.....\n#.#.#\n.....\n#.#.#"), 5)

    def test_solid_map_has_thirty_squares(self):
        self.assertEqual(solve("#####\n#####\n#####\n#####\n#####"), 30)


class EdgeCases(unittest.TestCase):
    def test_empty_map_and_no_square(self):
        self.assertEqual(solve("\n"), 0)
        self.assertEqual(solve("#..\n...\n..#"), 0)

    def test_rotated_square_does_not_count(self):
        self.assertEqual(solve(".#.\n#.#\n.#."), 0)

    def test_bad_maps_are_not_silently_accepted(self):
        with self.assertRaises(ValueError):
            solve("##\n#")
        with self.assertRaises(ValueError):
            solve("#x\n##")


if __name__ == "__main__":
    unittest.main()
