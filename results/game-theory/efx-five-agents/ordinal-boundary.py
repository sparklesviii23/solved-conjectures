"""Finite tests of the ordinal n+3 construction, including nonadditive rows.

Items are bits. The last agent prefers lower-numbered singleton bits.
Assignments are lists of bundle masks in agent order, last agent last.
The code uses enumeration in place of weighted matching for small n.
"""

from collections import Counter
from itertools import combinations, permutations
from random import Random


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1


def subsets(mask, size):
    return [sum(c) for c in combinations(bits(mask), size)]


def graph(values, assignment):
    edges = [[j for j, b in enumerate(assignment) if row[b] > row[own]]
             for row, own in zip(values, assignment)]
    roots = set(range(len(assignment))) - set().union(*edges)
    assert roots
    paths = {}
    for r in sorted(roots):
        queue = [[r]]
        for path in queue:
            i = path[-1]
            if (r, i) in paths:
                continue
            paths[r, i] = path
            queue.extend(path + [j] for j in edges[i])
    assert {i for _, i in paths} == set(range(len(assignment)))
    return sorted(roots), paths


def shift(assignment, *moves):
    out = assignment.copy()
    seen = set()
    for path, end in moves:
        assert not seen.intersection(path)
        seen.update(path)
        for i, j in zip(path, path[1:]):
            out[i] = assignment[j]
        out[path[-1]] = end
    return out


def objections(values, assignment, mask, size):
    return [(i, s) for s in subsets(mask, size)
            for i, (row, own) in enumerate(zip(values, assignment))
            if row[s] > row[own]]


def construct(values):
    all_goods = len(values[0]) - 1
    assert all_goods.bit_count() == len(values) + 4
    left = all_goods
    start = []
    for row in values:
        b = max(bits(left), key=row.__getitem__)
        start.append(b)
        left ^= b
    roots, paths = graph(values, start)
    pairs = objections(values, start, left, 2)
    if not pairs:
        triples = objections(values, start, left, 3)
        if not triples:
            return 'four', [start + [left]]
        j, triple = triples[0]
        r = next(r for r in roots if (r, j) in paths)
        pair = start[r] | (left ^ triple)
        return 'first menu', [shift(start, ([r], pair)) + [triple],
                              shift(start, (paths[r, j], triple)) + [pair]]

    j = pairs[0][0]
    r = next(r for r in roots if (r, j) in paths)
    t = left | start[r]
    h = t & -t
    lower = [max(row[b] for b in bits(t)) for row in values]
    score = None
    for p in subsets(t ^ h, 2):
        for slots in permutations([p] + list(bits(all_goods ^ t))):
            u = [row[b] for row, b in zip(values, slots)]
            if all(a >= b for a, b in zip(u, lower)) and (
                    score is None or sum(u) > score):
                score = sum(u)
                a, k, pair = list(slots), slots.index(p), p
    assert score is not None
    roots, paths = graph(values, a)
    left = t ^ pair
    pairs = objections(values, a, left, 2)
    if not pairs:
        return 'three', [a + [left]]
    for r in roots:
        if r != k and a[r] > h:
            w = next(bits(left ^ h))
            return 'lower root', [shift(a, ([r], a[r] | w)) + [left ^ w]]
    for r in roots:
        for i, q in pairs:
            if r != k and (r, i) in paths:
                return 'higher root', [
                    shift(a, (paths[r, i], q)) + [a[r] | (left ^ q)]]
    assert k in roots
    assert all((k, i) not in paths
               for i, _ in objections(values, a, t ^ h, 2))
    j, q = pairs[0]
    assert q & h and (k, j) in paths
    triple = t ^ q
    issues = objections(values, a, triple, 2)
    if issues:
        i, other = issues[0]
        y = next(r for r in roots if (r, i) in paths)
        return 'two paths', [
            shift(a, (paths[k, j], q), (paths[y, i], other))
            + [a[y] | (triple ^ other)]]
    return 'second menu', [shift(a, ([k], triple)) + [q],
                           shift(a, (paths[k, j], q)) + [triple]]


def check(values):
    branch, menu = construct(values)
    all_goods = len(values[0]) - 1
    for slots in menu:
        assert sorted(slots) == sorted(menu[0])
        assert len(slots) == len(values) + 1 and all(slots)
        u = 0
        for b in slots:
            assert not u & b
            u |= b
        assert u == all_goods
        for row, own in zip(values, slots):
            assert all(row[own] >= row[b ^ g] for b in slots for g in bits(b))
        if len(menu) == 1:
            # One slot fixed in advance. Every other deletion is empty
            # or a singleton no better than an item in the last slot.
            top = slots[-1] & -slots[-1]
            for b in slots[:-1]:
                for g in bits(b):
                    d = b ^ g
                    assert not d or (d.bit_count() == 1 and d >= top)
        else:
            # Two possible assignments. Every nonsingleton can be chosen.
            assert len(menu) == 2
            assert {b for b in slots if b.bit_count() > 1} == {x[-1] for x in menu}
    return branch


def additive(items):
    row = [0]
    for v in items:
        row += [x + v for x in row]
    return row


def general(m, rng):
    # Every superset is worth at least each of its immediate subsets.
    row = [0]
    for mask in range(1, 1 << m):
        row.append(max(row[mask ^ g] for g in bits(mask)) + rng.randrange(8))
    return row


def test():
    rng = Random(50126)
    count = Counter()
    for n in range(2, 6):
        m = n + 3
        for j in range(1000):
            if j % 3 == 0:
                rows = [general(m, rng) for _ in range(n - 1)]
            elif j % 3 == 1:
                rows = [additive(rng.randrange(16) for _ in range(m))
                        for _ in range(n - 1)]
            else:
                rows = [additive(2**rng.randrange(8) for _ in range(m))
                        for _ in range(n - 1)]
            count[check(rows)] += 1
    assert len(count) == 7
    print('ordinal n+3 tests', sum(count.values()), sorted(count.items()))


if __name__ == '__main__':
    test()
