"""Finite tests. Flow costs use 50-digit Decimal arithmetic at p=1/2."""

from decimal import Decimal as D, getcontext
from itertools import product
from fractions import Fraction as Q
from functools import cache

getcontext().prec = 50


@cache
def trees(n):
    all_orders = []
    for code in product(range(n), repeat=n - 2):
        alive = set(range(n))
        order = []
        for i, parent in enumerate(code):
            x = min(alive - set(code[i:]))
            order.append((x, parent))
            alive.remove(x)
        order.append(tuple(sorted(alive)))
        all_orders.append(order)
    assert len(all_orders) == n ** (n - 2)
    return all_orders


def cost(dist, v):
    # Minimum sum of square roots of |flow| times length.
    assert sum(v) == 0
    best = D("Infinity")
    for tree in trees(len(v)):
        w = list(v)
        val = D(0)
        for x, y in tree:
            val += (abs(w[x]) * dist[x][y]).sqrt()
            w[y] += w[x]
        best = min(best, val)
    return best


# Four terminals on a star. Removing the center compares intrinsic and ambient norms.
stars = 0
for lens in [(1, 1, 1, 1), (1, 3, 7, 9), (1, 2, 4, 8)]:
    radii = list(lens) + [0]
    dist = [
        [D(x + y) if i != j else D(0) for i, x in enumerate(radii)]
        for j, y in enumerate(radii)
    ]
    for v in [(1, 1, -1, -1), (3, -1, -1, -1), (5, -1, -2, -2), (0, 1, -2, 1)]:
        smaller = cost(dist, v)
        larger = cost(dist, v + (0,))
        assert larger <= smaller <= 8 * larger
        stars += 1

# Test approximate additivity when a normalized pair shrinks near a fixed support.
small = 0
for exponent in (2, 4, 8, 12, 16):
    eps = D(10) ** (-exponent)
    for center in (D(0), D("0.5"), D(1)):
        xs = [D(0), D(1), center + eps, center + 2 * eps]
        d = [[abs(x - y) for y in xs] for x in xs]
        for sign in (-1, 1):
            t = sign / eps
            joint = cost(d, (1, -1, t, -t))
            assert 2 - 4 * eps.sqrt() <= joint <= 2
            small += 1

# Exact constant check with z=(8C)^p in [1,512], U^p=2z.
for z in [Q(i, 4) for i in range(4, 2049)]:
    u = 2 * z
    b = 1 / (8 * u)
    e = 1 / (1024 * u * u)
    assert 1 - 2 * b - 2 * e >= Q(1, 2)
    assert min(1 / (2 * u) - b - e, b / (8 * z) - e) >= 1 / (128 * u * u)
print(
    f"{stars} star tests and {small} shrinking pair tests passed at p=1/2 (50-digit arithmetic)."
)
print(
    "2,045 exact checks of both lower bounds passed. Infinite sequences are treated in the proof."
)
