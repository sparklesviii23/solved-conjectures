"""Build the cyclic array. Check the array definition directly from the CSV."""

from collections import Counter
import csv
from itertools import combinations, product
from pathlib import Path
import sys

r = 13
D = (0, 1, 3, 9)
seeds = (
    ((0, 1), (0, 2), (1, 3), (1, 12)),
    ((1, 2), (1, 8), (2, 3), (2, 7)),
    ((0, 4), (0, 11), (2, 5), (2, 10)),
)
offsets = (
    (0, 1, 9, 3),
    (1, 9, 0, 3),
    (0, 1, 9, 3),
    (1, 3, 0, 9),
    (0, 9, 3, 1),
    (9, 0, 1, 3),
    (0, 1, 3, 9),
    (0, 1, 9, 3),
    (3, 9, 1, 0),
    (9, 1, 3, 0),
)


def shift(point, t):
    i, x = point
    return 0 if i < 0 else 1 + r * i + (x + t) % r


def construct():
    assert sorted((a - b) % r for a in D for b in D if a != b) == list(range(1, r))
    blocks = [((-1, 0), (0, 0), (1, 0), (2, 0))]
    for seed in seeds:
        for h in (1, 3, 9):
            blocks.append(tuple((i, h * x % r) for i, x in seed))
    assert sorted(shift(p, 0) for B in blocks for p in B) == list(range(40))
    assert sorted(
        shift(p, -a) for B, d in zip(blocks, offsets) for p, a in zip(B, d)
    ) == list(range(40))
    grid = [[0] * 40 for _ in range(13)]
    for j, (B, d) in enumerate(zip(blocks, offsets)):
        assert tuple(sorted(d)) == D
        for t in range(13):
            for p, a in zip(B, d):
                row = (t + a) % r
                col = shift(p, t)
                assert grid[row][col] == 0
                grid[row][col] = 1 + 13 * j + t
    return grid


def direct(grid):
    assert len(grid) == 13 and all(len(row) == 40 for row in grid)
    R = list(map(set, grid))
    C = list(map(set, zip(*grid)))
    assert all(len(line) == 40 for line in R)
    assert all(len(line) == 13 for line in C)
    assert Counter(x for row in grid for x in row) == Counter(
        {s: 4 for s in range(1, 131)}
    )
    assert all(len(a & b) == 10 for a, b in combinations(R, 2))
    assert all(len(a & b) == 1 for a, b in combinations(C, 2))
    assert all(len(a & b) == 4 for a, b in product(R, C))
    print("13 rows, 40 columns, 130 symbols of replication 4. No repeats.")
    print("78 row pairs: 10. 780 column pairs: 1. 520 mixed pairs: 4.")


if __name__ == "__main__":
    path = Path(__file__).with_name("array.csv")
    grid = construct()
    if sys.argv[1:] == ["--write"]:
        with path.open("w", newline="") as out:
            csv.writer(out, lineterminator="\n").writerows(grid)
    with path.open() as inp:
        data = [list(map(int, row)) for row in csv.reader(inp)]
    direct(data)
    assert grid == data
    print("All 520 cells agree with the construction.")
