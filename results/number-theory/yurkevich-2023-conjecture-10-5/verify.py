"""Independent coefficient extraction for the rational diagonal."""

from collections import Counter
from math import comb, isclose, sqrt


def denominator_term(a, b):
    # Build XYUV + UV^2 by multiplying factors (1+x_i), (1+y_i)
    # and shifting the first term by the all-ones vector.
    d = a + b - 1
    poly = Counter()
    for shift in (0, 1):
        p = Counter({(shift,) * d: 1})
        for i in range(d):
            count = 2 if not shift and i >= a - 1 else 1
            for _ in range(count):
                q = p.copy()
                for x, c in p.items():
                    q[x[:i] + (x[i] + 1,) + x[i + 1 :]] += c
                p = q
        poly.update(p)
    return poly


def check(a, b, bound):
    d = a + b - 1
    p = denominator_term(a, b)
    # Check the Newton support and positivity after dividing by XY.
    assert p[(0,) * d] > 0 and p[(1,) * d] > 0 and min(p.values()) > 0
    assert all(p[tuple(1 + int(i == j) for i in range(d))] > 0 for j in range(d))
    # A meet-in-the-middle product takes the diagonal of each power.
    powers = [Counter({(0,) * d: 1})]
    for _ in range((bound + 1) // 2):
        q = Counter()
        for x, c in powers[-1].items():
            for y, e in p.items():
                q[tuple(i + j for i, j in zip(x, y))] += c * e
        powers.append(q)
    for n in range(bound + 1):
        u, v = powers[n // 2], powers[(n + 1) // 2]
        diag = sum(c * v[tuple(n - i for i in x)] for x, c in u.items())
        assert diag == sum(comb(n, k) ** a * comb(n + k, k) ** b for k in range(n + 1))


if __name__ == "__main__":
    cases = 0
    for degree, bound in ((2, 30), (3, 20), (4, 12), (5, 8), (6, 4), (7, 2)):
        for a in range(1, degree):
            check(a, degree - a, bound)
            cases += bound + 1
    print(cases, "exact diagonal coefficient comparisons passed.")
    # In dimension one, P=3+2y+1/y. Differentiate both log-roots.
    for w in (6, 7, 9, 13, 16, 30):
        delta = sqrt((w - 3) ** 2 - 8)
        hi = (w - 3 + delta) / 4
        lo = 1 / (2 * hi)
        density = w / (2 * hi - 1 / hi) - w / (2 * lo - 1 / lo)
        # A circuit negates the central Delannoy generating function.
        twice = 2 / sqrt(1 - 6 / w + 1 / w**2)
        assert isclose(density, twice, rel_tol=1e-12)
    print("Dimension one: six numerical checks of the variation magnitude passed.")
