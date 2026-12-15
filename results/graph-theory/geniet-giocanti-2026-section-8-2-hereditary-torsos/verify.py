"""Exact finite checks of the torso construction and square cycle bases."""

from collections import Counter
from itertools import product


def squares(r, s):
    pivots = {}
    loads = Counter()
    for i, j in product(range(r - 1), range(s - 1)):
        cycle = [u * s + v for u, v in product((i, i + 1), (j, j + 1))]
        loads.update(cycle)
        z = sum(1 << e for e in cycle)
        while z:
            p = z.bit_length() - 1
            if p not in pivots:
                break
            z ^= pivots[p]
        assert z
        pivots[p] = z
    assert len(pivots) == (r - 1) * (s - 1)
    assert max(loads.values(), default=0) <= 4


def check(r, s):
    root = set(range(r + s))
    full = set(product(range(r), range(r, r + s)))
    count = children = 0
    for mask in range(1 << len(full)):
        core = {e for i, e in enumerate(sorted(full)) if mask >> i & 1}
        seen = {0}
        while True:
            nxt = seen | {x for e in core if seen.intersection(e) for x in e}
            if nxt == seen:
                break
            seen = nxt
        if seen != root:
            continue
        count += 1
        edges = set(core)
        leaves = []
        for w, (a, b) in enumerate(sorted(full - core), len(root)):
            edges.add((a, w))
            leaves.append({a, b, w})
        children += len(leaves)
        torso = set(core)
        covered = set(core)
        private = set()
        for bag in leaves:
            assert len(bag & root) == 2
            a, b = sorted(bag & root)
            (w,) = bag - root
            assert w not in private
            private.add(w)
            real = {e for e in edges if set(e) <= bag}
            assert real == {(a, w)}
            assert (real | {(a, b)}) == set(product((a,), (b, w)))
            covered.update(real)
            torso.add((a, b))
        assert torso == full
        assert covered == edges
        assert len(edges) - len(root) - len(private) == len(core) - len(root)
    return count, children


if __name__ == "__main__":
    for r, s in product(range(1, 17), repeat=2):
        squares(r, s)
    print("Complete bipartite square bases checked:", 16**2)
    counts, leaves = check(3, 4)
    print("Connected bipartite cores on fixed sides of size 3 and 4:", counts)
    print("Leaves and their completed torsos:", leaves)
