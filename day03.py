#!/usr/bin/env python3
"""Advent of Code 2026, day 3: Foggy Forest (part one)."""

import sys


def solve(text: str) -> int:
    """Count axis-aligned squares whose four corners all contain trees."""
    if not text.strip():
        return 0
    rows = text.splitlines()
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("the map must be a non-empty rectangle")
    if any(character not in "#." for row in rows for character in row):
        raise ValueError("the map may contain only trees (#) and ground (.)")

    squares = 0
    for top in range(len(rows)):
        for bottom in range(top + 1, len(rows)):
            distance = bottom - top
            if distance >= width:
                break
            for left in range(width - distance):
                right = left + distance
                if (
                    rows[top][left] == "#"
                    and rows[top][right] == "#"
                    and rows[bottom][left] == "#"
                    and rows[bottom][right] == "#"
                ):
                    squares += 1
    return squares


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
