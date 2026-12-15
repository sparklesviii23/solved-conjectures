"""Counting rule for the T-equivariant cohomology of OG(n,2n+1).

The list of minimal excluded words is computed by exact polynomial
reduction. The finite coloring definition gives the same list (paper.tex).
Parts of a strict partition are stored as bits, with part i at position i-1.
"""

from functools import lru_cache
from itertools import product
from math import gcd


def parts(mask):
    return [i + 1 for i in range(mask.bit_length()) if mask >> i & 1][::-1]


def size(mask):
    return sum(parts(mask))


def within(a, b):
    small, large = parts(a), parts(b)
    return len(small) <= len(large) and all(i <= j for i, j in zip(small, large))


def roots(n):
    # A triple (i, sign, j) stands for t_i + sign*t_j with i>j.
    return [
        (i, s, j)
        for i in range(1, n + 1)
        for s, j in [(0, 0)] + [(s, j) for j in range(1, i) for s in (-1, 1)]
    ]


def simple_choices(root):
    i, s, j = root
    return (
        list(range(j + 1, i + 1))
        if s == -1
        else list(range(1, i + 1)) + list(range(1, j + 1))
    )


def add(a, b):
    return tuple(i + j for i, j in zip(a, b))


def sub(a, b):
    return tuple(i - j for i, j in zip(a, b))


def divides(a, b):
    return all(i <= j for i, j in zip(a, b))


def order(word):
    return word


def term(f, u, c):
    if not c:
        return
    f[u] = f.get(u, 0) + c
    if not f[u]:
        del f[u]


def primitive(f):
    content = gcd(*f.values())
    if content > 1:
        for u in f:
            f[u] //= content


def reduce_row(f, basis):
    # Only the largest term needs to be reduced.
    while f:
        u = max(f, key=order)
        for v, row in basis:
            if divides(v, u):
                break
        else:
            primitive(f)
            return u
        offset = sub(u, v)
        a, b = f[u], row[v]
        for x in f:
            f[x] *= b
        for x, c in row.items():
            term(f, add(x, offset), -a * c)
        primitive(f)
    return None


def excluded(generators):
    basis = []
    import heapq

    pending = []

    def insert(f):
        u = reduce_row(f, basis)
        if u is None:
            return
        for i, (v, row) in enumerate(basis):
            if any(x and y for x, y in zip(u, v)):
                heapq.heappush(pending, (sum(map(max, u, v)), i, len(basis)))
        basis.append((u, f))

    for f in generators:
        insert(dict(f))
    while pending:
        _, i, j = heapq.heappop(pending)
        u, p = basis[i]
        v, q = basis[j]
        w = tuple(map(max, u, v))
        f = {}
        for x, c in p.items():
            term(f, add(x, sub(w, u)), c * q[v])
        for x, c in q.items():
            term(f, add(x, sub(w, v)), -c * p[u])
        insert(f)
    return tuple(
        u for u, _ in basis if not any(v != u and divides(v, u) for v, _ in basis)
    )


def sign(mask, i):
    return (-1) ** ((mask & ((1 << (i - 1)) - 1)).bit_count())


def act(mask, root):
    i, s, j = root
    if s == 0:
        c = (-1) ** mask.bit_count()
    else:
        if bool(mask >> (j - 1) & 1) != (s == 1):
            return None
        c = sign(mask, j)
        mask ^= 1 << (j - 1)
    if not mask >> (i - 1) & 1:
        return None
    return mask ^ (1 << (i - 1)), c * sign(mask, i)


@lru_cache(None)
def tables(n):
    count = 1 << n
    variables = count + n * n
    unit = [tuple(int(i == j) for i in range(variables)) for j in range(variables)]
    spin = []
    for a in range(count):
        for b in range(a, count):
            f = {}
            term(f, add(unit[a], unit[b]), (-1) ** (a.bit_count() + b.bit_count()) - 1)
            for i in range(1, n + 1):
                bit = 1 << (i - 1)
                if (a ^ b) & bit:
                    term(
                        f,
                        add(unit[a ^ bit], unit[b ^ bit]),
                        2 * sign(a, i) * sign(b, i),
                    )
            if f:
                primitive(f)
                if f not in spin:
                    spin.append(f)
    moved = [{unit[i]: 1} for i in range(count)]
    for h, root in enumerate(roots(n)):
        before = moved
        moved = [dict(f) for f in before]
        for i, f in enumerate(before):
            a = act(i, root)
            if a is None:
                continue
            j, c = a
            for u, v in f.items():
                term(moved[j], add(u, unit[count + h]), c * v)
    return unit, spin, moved


def lists(n, lam, mu, nu):
    unit, spin, moved = tables(n)
    for i in range(1 << n):
        if not within(lam, i) or not within(i, nu):
            yield {unit[i]: 1}
    yield from spin
    for i in range(1 << n):
        if not within(mu, i):
            yield moved[i]


def root_sets(bad, count, i, d):
    # A missing-root set must hit all exclusions containing no other spin letter.
    edges = [
        frozenset(j for j, x in enumerate(u[count:]) if x)
        for u in bad
        if not any(u[:i]) and not any(u[i + 1 : count])
    ]
    if any(not e for e in edges):
        return
    found = set()

    def visit(sofar):
        left = [e for e in edges if e.isdisjoint(sofar)]
        if not left:
            if len(sofar) != d:
                raise RuntimeError("Unexpected dimension")
            found.add(tuple(sorted(sofar)))
        elif len(sofar) < d:
            for j in min(left, key=len):
                visit(sofar | {j})

    visit(set())
    yield from sorted(found)


def words(n, lam, mu, nu):
    """Yield (surviving spin index, missing root indices, exponent tuple)."""
    d = size(lam) + size(mu) - size(nu)
    if not within(lam, nu) or not within(mu, nu) or d < 0:
        return
    bad = excluded(lists(n, lam, mu, nu))
    count = 1 << n
    for i in range(count):
        if not within(lam, i) or not within(i, nu):
            continue
        for omitted in root_sets(bad, count, i, d):
            keep = [h for h in range(count) if h != i] + [count + j for j in omitted]
            restricted = [tuple(u[h] for h in keep) for u in bad]
            if any(not any(v) for v in restricted):
                continue
            bounds = [None] * len(keep)
            for v in restricted:
                positions = [j for j, x in enumerate(v) if x]
                if len(positions) == 1:
                    j = positions[0]
                    if bounds[j] is None or v[j] < bounds[j]:
                        bounds[j] = v[j]
            if None in bounds:
                raise RuntimeError("Unexpected positive-dimensional slice")
            for u in product(*(range(b) for b in bounds)):
                if not any(divides(v, u) for v in restricted):
                    yield i, omitted, u


def coefficient(n, lam, mu, nu):
    """Return a dictionary from gamma exponent vectors to multiplicities."""
    result = {}
    r = roots(n)
    for _, indices, _ in words(n, lam, mu, nu):
        for labels in product(*(simple_choices(r[j]) for j in indices)):
            exponent = tuple(labels.count(i) for i in range(1, n + 1))
            result[exponent] = result.get(exponent, 0) + 1
    return result


def mask(n, partition):
    if not all(1 <= x <= n for x in partition) or len(set(partition)) != len(partition):
        raise ValueError("Parts must be distinct and between 1 and n")
    return sum(1 << (x - 1) for x in partition)


def multiply(n, lam, mu):
    a = mask(n, lam)
    b = mask(n, mu)
    for nu in range(1 << n):
        c = coefficient(n, a, b, nu)
        if c:
            yield tuple(parts(nu)), c


if __name__ == "__main__":
    for shape, c in multiply(2, [2], [2]):
        print(shape, c)
