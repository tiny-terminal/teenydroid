import random
import unittest

from day06 import layout, parse_manual, solve

EXAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def grid_manual(size: int, offset: int = 0) -> str:
    """Serialize a labeled grid in an order unrelated to its geometry."""
    def node(x, y):
        return offset + y * size + x + 1

    lines = []
    for y in range(size):
        for x in range(size):
            neighbors = []
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < size and 0 <= ny < size:
                    neighbors.append(node(nx, ny))
            lines.append(f"{node(x, y)}-{','.join(map(str, neighbors))}")
    random.Random(606).shuffle(lines)
    return "\n".join(lines) + "\n"


class Day06Tests(unittest.TestCase):
    def test_public_example(self):
        self.assertEqual(solve(EXAMPLE), 6)

    def test_manual_order_does_not_matter(self):
        lines = EXAMPLE.strip().splitlines()
        for seed in range(20):
            random.Random(seed).shuffle(lines)
            self.assertEqual(solve("\n".join(lines)), 6)

    def test_larger_grids_and_offsets(self):
        for size in (3, 5, 7, 9):
            for offset in (0, 100, 10_000):
                with self.subTest(size=size, offset=offset):
                    self.assertEqual(
                        solve(grid_manual(size, offset)),
                        offset + size * size // 2 + 1,
                    )

    def test_all_corner_orientations(self):
        graph = parse_manual(EXAMPLE)
        size, positions = layout(graph)
        self.assertEqual(size, 3)
        self.assertEqual(len(positions), 9)
        self.assertEqual(set(positions), set(graph))

    def test_rejects_disconnected_graph(self):
        graph = parse_manual(grid_manual(4))
        graph[1].remove(2)
        graph[2].remove(1)
        graph[1].add(4)
        graph[4].add(1)
        graph[2].add(4)
        graph[4].add(2)
        graph[4].remove(8)
        graph[8].remove(4)
        graph[4].add(12)
        graph[12].add(4)
        graph[8].add(12)
        graph[12].add(8)
        with self.assertRaises(ValueError):
            layout(graph)

    def test_rejects_non_square_node_count(self):
        with self.assertRaisesRegex(ValueError, "square grid"):
            solve("1-2\n2-1,3\n3-2\n")

    def test_rejects_extra_wire(self):
        with self.assertRaises(ValueError):
            solve(EXAMPLE + "1-5\n5-1\n")

    def test_rejects_self_loop(self):
        with self.assertRaisesRegex(ValueError, "itself"):
            solve("1-1\n")

    def test_rejects_duplicate_connection(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            solve("1-2,2\n")

    def test_rejects_even_square_without_one_center(self):
        with self.assertRaisesRegex(ValueError, "even-sized"):
            solve(grid_manual(4))


if __name__ == "__main__":
    unittest.main()
