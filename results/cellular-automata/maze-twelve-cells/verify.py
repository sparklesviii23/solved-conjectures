"""Audit the Maze catalogue without importing either generator.

A line lists the rows of the tight bounding rectangle in order, separated
by '/'. The alphabet is 'O' for live and '.' for dead. Coordinates in
this checker are ordered pairs (row, column) on the infinite plane.
"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys

CATALOGUE = Path(__file__).with_name('patterns.txt')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parse(line):
    rows = line.split('/')
    require(set(line) <= set('.O/'), 'bad cell character')
    width = len(rows[0])
    require(all(len(row) == width for row in rows), 'unequal row lengths')
    require('O' in rows[0] and 'O' in rows[-1] and any(r[0] == 'O' for r in rows)
            and any(r[-1] == 'O' for r in rows), 'nonminimal rectangle')
    live = frozenset((i, j) for i, row in enumerate(rows)
                     for j, char in enumerate(row) if char == 'O')
    require(len(live) == 12, 'wrong population')
    return live


def orbit(live):
    """The rectangle transforms by a reflection and successive quarter turns."""
    pictures = set()
    h, w = max(r for r, c in live), max(c for r, c in live)
    for _ in range(4):
        pictures.add(tuple(sorted(live)))
        pictures.add(tuple(sorted((r, w-c) for r, c in live)))
        live = [(c, h-r) for r, c in live]
        h, w = w, h
    return pictures


@lru_cache(maxsize=None)
def neighbors(site):
    r, c = site
    return frozenset((r+i, c+j) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j)


def stable(live):
    counts = Counter(q for cell in live for q in neighbors(cell))
    return (all(1 <= counts[p] <= 5 for p in live)
            and all(k != 3 or p in live for p, k in counts.items()))


def components(live):
    remaining = set(live)
    while remaining:
        group = {remaining.pop()}
        todo = set(group)
        while todo:
            found = remaining & neighbors(todo.pop())
            remaining -= found
            group |= found
            todo |= found
        yield frozenset(group)


def partitions(groups):
    """Generate all unordered partitions by inserting the first component."""
    if not groups:
        yield ()
        return
    first = groups[0]
    for part in partitions(groups[1:]):
        yield (first,) + part
        for i, block in enumerate(part):
            yield part[:i] + (block | first,) + part[i+1:]


def audit():
    keys = set()
    islands, sizes = Counter(), Counter()
    last = ()
    for line in CATALOGUE.read_text(encoding='ascii').splitlines():
        live = parse(line)
        require(stable(live), 'unstable pattern ' + line)
        pieces = list(components(live))
        require(all(len(p) == 1 or not all(stable(b) for b in p)
                    for p in partitions(pieces)), 'stable partition ' + line)
        images = orbit(live)
        key = tuple(sorted(live))
        require(key == min(images) and key > last, 'noncanonical or unsorted ' + line)
        keys.add(key)
        last = key
        islands[len(pieces)] += 1
        sizes[len(images)] += 1
    print('strict classes by number of islands:', sorted(islands.items()))
    print('strict classes by orbit size:', sorted(sizes.items()))
    print('translation classes:', sum(i*v for i, v in sizes.items()))
    print('strict classes up to translations and D4:', len(keys))
    require(len(keys) == 40747, 'wrong number of classes')
    return keys


if __name__ == '__main__':
    expected = audit()
    for arg in sys.argv[1:]:
        lines = Path(arg).read_text(encoding='ascii').splitlines()
        actual = {min(orbit(parse(s))) for s in lines}
        require(len(lines) == len(actual) and actual == expected, 'catalogues differ')
        print('exact catalogue match:', len(actual))
