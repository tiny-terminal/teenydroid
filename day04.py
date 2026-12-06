#!/usr/bin/env python3
"""Advent of Code 2026, day 4: Perilous Pier (part one)."""

import sys

COLORS = frozenset("roygbv?")


def instruction_count(barcode: str) -> int:
    """Return the shortest repeating instruction compatible with a barcode."""
    if not barcode:
        raise ValueError("each barcode must contain at least one character")
    if any(character not in COLORS for character in barcode):
        raise ValueError("barcodes may contain only r, o, y, g, b, v and ?")

    for period in range(1, len(barcode) + 1):
        residue_colors = {}
        for index, color in enumerate(barcode):
            if color == "?":
                continue
            residue = index % period
            previous = residue_colors.setdefault(residue, color)
            if previous != color:
                break
        else:
            return period
    raise AssertionError("the full barcode is always a compatible instruction")


def solve(text: str) -> int:
    """Sum the shortest instruction counts for all barcodes in the input."""
    if not text:
        return 0
    return sum(instruction_count(line) for line in text.splitlines())


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
