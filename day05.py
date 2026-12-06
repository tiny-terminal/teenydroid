#!/usr/bin/env python3
"""Advent of Code 2026, day 5: Rhythmic Factory (part one)."""

import re
import sys

BUTTON = re.compile(r"\[(?:oct|bksp|(?:\*|/)?[1-9][0-9]*|[0-9]+->[0-9]+)\]")


def apply_button(value: int, button: str) -> int:
    """Apply one fancy-microwave button to a displayed integer."""
    if button == "oct":
        return int(format(value, "o"))
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        divisor = int(button[1:])
        if divisor == 0:
            raise ValueError("a microwave cannot divide by zero")
        return value // divisor
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    if value == 0:
        return int(button)
    return int(str(value) + button)


def parse_buttons(text: str) -> list[str]:
    """Read exactly the bracketed buttons, allowing layout whitespace."""
    buttons = BUTTON.findall(text)
    remainder = BUTTON.sub("", text)
    if remainder.strip():
        raise ValueError("input contains text that is not a microwave button")
    if not buttons:
        raise ValueError("at least one microwave button is required")
    return [button[1:-1] for button in buttons]


def reachable(buttons: list[str], presses: int = 3) -> set[int]:
    """Return every distinct value reachable using no more than `presses`."""
    if not 0 <= presses <= 3:
        raise ValueError("part one explores between zero and three presses")
    values = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {
            apply_button(value, button)
            for value in frontier
            for button in buttons
        }
        values.update(frontier)
    return values


def solve(text: str) -> int:
    """Sum all values reachable in at most three presses."""
    return sum(reachable(parse_buttons(text)))


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
