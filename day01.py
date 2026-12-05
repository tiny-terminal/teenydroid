#!/usr/bin/env python3
"""Advent of Code 2026, day 1: Dusty Shed (part one)."""

from collections import Counter
import sys


def solve(text: str) -> int:
    ids = [int(line) for line in text.splitlines() if line.strip()]
    if len(ids) < 3:
        raise ValueError("the puzzle input must contain at least three IDs")
    counts = Counter(ids)
    ranked = sorted(counts, key=lambda value: (-counts[value], value))
    if len(ranked) < 3:
        raise ValueError("the puzzle input must contain at least three distinct IDs")
    result = 1
    for value in ranked[:3]:
        result *= value
    return result


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
