"""Small direct checks for Küstner, Open Problem 4.20. No external packages."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd

F = [0, 1]
for _ in range(24):
    F.append(F[-1] + F[-2])


@lru_cache(None)
def parts(w, t):
    if not w:
        return ((),) if t == 0 else ()
    return tuple(
        (a,) + u for a in range(t // w[0] + 1) for u in parts(w[1:], t - a * w[0])
    )


def imbalance(rows, cols):
    counts = Counter()
    for perm in permutations(range(len(rows))):
        colors = []
        for (j, v), k in zip(rows, perm):
            diff = tuple(a - b for a, b in zip(cols[k], v))
            if min(diff, default=0) < 0:
                break
            colors.append((j, diff))
        else:
            inversions = sum(a > b for a, b in combinations(perm, 2))
            counts[tuple(sorted(colors))] += (-1) ** inversions
    return any(counts.values())


def increment(rows, cols, old):
    if old == len(rows):
        return False
    return any(
        imbalance(r, c + (cols[-1],))
        for r in combinations(rows, old + 1)
        for c in combinations(cols[:-1], old)
    )


def counts(w, deg, t):
    rows = [(j, v) for j, d in enumerate(deg) for v in parts(w, t - d)]
    cols = parts(w, t)
    b = 0
    for i in range(len(cols)):
        b += increment(rows, cols[: i + 1], b)
    return len(cols) - b


def mul(poly, exponents):
    p = poly[:]
    for e in exponents:
        p += [0] * e
        for i in reversed(range(e, len(p))):
            p[i] -= p[i - e]
    return p


def small():
    pairs = [(1, 1), (1, 4), (2, 2), (2, 3), (2, 4), (3, 4), (3, 5)]
    for m, n in pairs:
        w = tuple(F[2 : m + 1])
        deg = F[n + 1 : n + m]
        vals = [counts(w, deg, t) for t in range(sum(deg) - sum(w) + 1)]
        assert mul(vals, w) == mul([1], deg)
        print((m, n), vals)


def support():
    tested = 0
    for m in range(2, 12):
        for n in range(m, 14):
            if gcd(m, n) > 2:
                continue
            for k in range(1, m):
                for I in combinations(range(2, m + 1), k):
                    w = [F[i] for i in I]
                    reach = 1
                    limit = F[n + m - 1]
                    mask = (1 << (limit + 1)) - 1
                    for a in w:
                        while a <= limit:
                            reach = (reach | (reach << a)) & mask
                            a *= 2
                    assert sum((reach >> F[j]) & 1 for j in range(n + 1, n + m)) >= k
                    tested += 1
    print("Subsets checked for representable degrees", tested)


if __name__ == "__main__":
    small()
    support()
