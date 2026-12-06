#!/usr/bin/env python3
"""Advent of Code 2026, day 6: Obscured Airfield (part one)."""

import re
import sys
from collections import defaultdict, deque
from math import isqrt

LINE = re.compile(r"([0-9]+)-([0-9]+(?:,[0-9]+)*)")


def parse_manual(text: str) -> dict[int, set[int]]:
    """Read an undirected adjacency list, rejecting contradictory input."""
    graph: dict[int, set[int]] = defaultdict(set)
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        match = LINE.fullmatch(line)
        if not match:
            raise ValueError(f"invalid instruction line: {raw!r}")
        source = int(match.group(1))
        targets = [int(value) for value in match.group(2).split(",")]
        if source in targets:
            raise ValueError("a light cannot be connected to itself")
        if len(targets) != len(set(targets)):
            raise ValueError(f"duplicate connection on line: {raw!r}")
        for target in targets:
            graph[source].add(target)
            graph[target].add(source)
    if not graph:
        raise ValueError("the instruction manual is empty")
    return dict(graph)


def layout(graph: dict[int, set[int]]) -> tuple[int, dict[int, tuple[int, int]]]:
    """Embed a connected square grid, up to rotation and reflection.

    A corner fixes two perpendicular directions. Propagating each neighbor's
    displacement along every edge then determines every light's coordinates.
    """
    seen = set()
    stack = [next(iter(graph))]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        stack.extend(graph[node] - seen)
    if len(seen) != len(graph):
        raise ValueError("the lighting system is disconnected")

    size = isqrt(len(graph))
    if size * size != len(graph) or size < 2:
        raise ValueError("the lights do not form a nontrivial square grid")
    if any(len(neighbors) not in (2, 3, 4) for neighbors in graph.values()):
        raise ValueError("a square-grid light has two, three, or four neighbors")

    corners = [node for node, neighbors in graph.items() if len(neighbors) == 2]
    if len(corners) != 4:
        raise ValueError("a square grid must have exactly four corners")

    def distances_from(start: int) -> dict[int, int]:
        distances = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in distances:
                    distances[neighbor] = distances[node] + 1
                    queue.append(neighbor)
        return distances

    for corner in corners:
        distances = distances_from(corner)
        if len(distances) != len(graph):
            continue
        adjacent_corners = [
            other for other in corners
            if other != corner and distances[other] == size - 1
        ]
        opposite = [
            other for other in corners
            if other != corner and distances[other] == 2 * (size - 1)
        ]
        if len(adjacent_corners) != 2 or len(opposite) != 1:
            continue

        # Put this corner at (0, 0) and one adjacent corner at (size-1, 0).
        # For every grid point, x+y is its distance from the first corner,
        # while (size-1-x)+y is its distance from the adjacent corner.
        side_distances = distances_from(adjacent_corners[0])
        positions = {}
        for node in graph:
            x = (size - 1 + distances[node] - side_distances[node]) // 2
            y = distances[node] - x
            positions[node] = (x, y)

        expected = {(x, y) for x in range(size) for y in range(size)}
        if set(positions.values()) != expected:
            continue
        by_position = {xy: node for node, xy in positions.items()}
        for node, neighbors in graph.items():
            x, y = positions[node]
            adjacent = {
                by_position[(ox, oy)]
                for ox, oy in ((x-1, y), (x+1, y), (x, y-1), (x, y+1))
                if (ox, oy) in by_position
            }
            if adjacent != neighbors:
                break
        else:
            return size, positions
    raise ValueError("connections do not describe a square grid")


def solve(text: str) -> int:
    """Return the ID at the center of the odd-sized square light grid."""
    size, positions = layout(parse_manual(text))
    if size % 2 == 0:
        raise ValueError("an even-sized square has no single central light")
    middle = size // 2
    return next(node for node, xy in positions.items() if xy == (middle, middle))


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
