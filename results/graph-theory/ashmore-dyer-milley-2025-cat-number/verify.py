from itertools import combinations
from functools import lru_cache
import csv


def indices(a):
    while a:
        b = a & -a
        yield b.bit_length() - 1
        a ^= b


def edges(g):
    return [(u, v) for u, row in enumerate(g) for v in indices(row) if v > u]


def toggle(g, u, v):
    a = list(g)
    if v == len(a):
        a.append(0)
    a[u] ^= 1 << v
    a[v] ^= 1 << u
    return tuple(a)


def canonical(g):
    # Ordered partition refinement with individualization and a twin shortcut.
    def rec(cells):
        while True:
            new = []
            for cell in cells:
                if cell.bit_count() == 1:
                    new.append(cell)
                    continue
                groups = {}
                for v in indices(cell):
                    key = tuple((g[v] & s).bit_count() for s in cells)
                    groups[key] = groups.get(key, 0) | (1 << v)
                new.extend(groups[k] for k in sorted(groups))
            if len(new) == len(cells):
                break
            cells = new
        if len(cells) == len(g):
            return tuple(
                sum(1 << j for j, c in enumerate(cells) if g[a.bit_length() - 1] & c)
                for a in cells
            )
        i = min(
            (i for i, c in enumerate(cells) if c.bit_count() > 1),
            key=lambda j: cells[j].bit_count(),
        )
        choices = []
        for v in indices(cells[i]):
            if any(not ((g[v] ^ g[u]) & ~((1 << v) | (1 << u))) for u in choices):
                continue
            choices.append(v)
        return min(
            rec(cells[:i] + [1 << v, cells[i] ^ (1 << v)] + cells[i + 1 :])
            for v in choices
        )

    return rec([(1 << len(g)) - 1])


def three(g):
    out = 0
    for v, row in enumerate(g):
        arms = [(u, g[u] ^ (1 << v)) for u in indices(row) if g[u].bit_count() >= 2]
        if len(arms) >= 3:
            out |= 1 << v
        elif len(arms) == 2:
            (a, x), (b, y) = arms
            if x != 1 << b or y != 1 << a:
                out |= 1 << v
    return out


def four(g):
    valid = (1 << len(g)) - 1
    es = edges(g)
    if not es:
        return False
    for u, v in es:
        h = toggle(g, u, v)
        w = three(h)
        if not w:
            return False
        rest = valid
        while rest:
            comp = front = rest & -rest
            while front:
                step = 0
                for a in indices(front):
                    step |= h[a]
                front = step & ~comp
                comp |= front
            rest &= ~comp
            possible = w & comp
            if not possible:
                valid &= ~comp
            elif possible.bit_count() == 1:
                valid &= ~possible
        if not valid:
            return False
    return True


def catalogue():
    frontier = {(2, 1)}
    minimal = []
    for size in range(2, 13):
        found = set()
        for g in frontier:
            for u, v in combinations(range(len(g) + 1), 2):
                if not (g[u] >> v & 1):
                    found.add(canonical(toggle(g, u, v)))
        frontier = set()
        before = len(minimal)
        for g in sorted(found):
            score = four(g)
            assert score == bool(play(g, 4))
            if not score:
                frontier.add(g)
            elif all(not four(toggle(g, u, v)) for u, v in edges(g)):
                minimal.append(g)
        print(size, len(found), len(frontier), len(minimal) - before, flush=True)
    return minimal


@lru_cache(maxsize=30000)
def play(g, j):
    # Direct play, without using the distance or obstruction lemmas.
    eligible = sum((1 << v) for v, row in enumerate(g) if row)
    if j == 1:
        return eligible
    if j == 2:
        return sum(1 << v for v, row in enumerate(g) if row.bit_count() >= 2)
    for u, v in edges(g):
        h = toggle(g, u, v)
        next_positions = play(h, j - 1)
        if not next_positions:
            return 0
        for start in indices(eligible):
            reached = 1 << start
            todo = [start]
            for at in todo:
                todo.extend(indices(h[at] & ~reached))
                reached |= h[at]
            if not (reached & next_positions & ~(1 << start)):
                eligible ^= 1 << start
        if not eligible:
            return 0
    return eligible


if __name__ == "__main__":
    print("Edges, candidates, below four, new minimal graphs")
    catalogue_data = catalogue()
    assert len(catalogue_data) == 20
    rows = [(i, u, v) for i, g in enumerate(catalogue_data, 1) for u, v in edges(g)]
    with open("edges.csv", newline="") as src:
        reader = csv.reader(src)
        assert next(reader) == ["graph", "u", "v"]
        assert rows == [tuple(map(int, row)) for row in reader]
    for g in catalogue_data:
        assert play(g, 4)
        assert all(not play(toggle(g, u, v), 4) for u, v in edges(g))
    print("All 20 edge lists agree. Direct game checks passed.")
