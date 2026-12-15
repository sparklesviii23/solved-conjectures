"""Finite checks for the tree split and the two-agent product estimate."""

from fractions import Fraction
from itertools import product


def tree(n, code):
    # Decode a Prüfer sequence.
    available = set(range(n))
    edges = []
    for pos, x in enumerate(code):
        leaf = min(available.difference(code[pos:]))
        edges.append((leaf, x))
        available.remove(leaf)
    edges.append(tuple(sorted(available)))
    return edges


def split_possible(n, edges, weights):
    # Masses are scaled by three. Any needed edge cut is then integral.
    adj = [[] for _ in range(n)]
    for (x, y), w in zip(edges, weights):
        adj[x].append((y, 3 * w))
        adj[y].append((x, 3 * w))

    def mass(x, parent):
        return sum(w + mass(y, x) for y, w in adj[x] if y != parent)

    target = sum(weights)
    for x in range(n):
        partial = {0}
        for y, w in adj[x]:
            below = mass(y, x)
            if below <= target <= below + w:
                return True
            partial |= {z + below + w for z in partial}
        if any(target <= z <= 2 * target for z in partial):
            return True
    return False


cases = 0
for n in range(2, 6):
    for code in product(range(n), repeat=n - 2):
        edges = tree(n, code)
        for weights in product(range(3), repeat=n - 1):
            if any(weights):
                assert split_possible(n, edges, weights)
                cases += 1
print(f"Weighted labelled trees with a connected balanced split: {cases}")

values = {Fraction(i, d) for d in range(1, 25) for i in range(d + 1)}
bounds = []
for x in values:
    if 1 <= 3 * x <= 2:
        for y in values:
            bounds.append(max(y * (1 - x), (1 - y) * x))
assert min(bounds) == Fraction(2, 9)
print(f"Rational value pairs: {len(bounds)}. Minimum product factor: {min(bounds)}.")
