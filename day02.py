#!/usr/bin/env python3
"""Advent of Code 2026, day 2: Fulminating Farmland (part one)."""

import sys

COLORS = "roygbv"


def solve(program: str) -> int:
    instructions = "".join(program.split())
    if any(color not in COLORS for color in instructions):
        raise ValueError("the program may contain only r, o, y, g, b and v")
    position = 0
    distance = 0
    for color in instructions:
        target = COLORS.index(color)
        step = (target - position) % len(COLORS)
        if step == 0:
            step = len(COLORS)
        distance += step
        position = target
    return distance


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
