"""Exact finite parts of the diameter argument. Python standard library only."""

from fractions import Fraction as Q
from math import gcd, isqrt


def recurrence(r, b, c):
    """Coefficients in descending order for F_1=x+b, F_n=x F_{n-1}-c F_{n-2}."""
    f, g = [1], [1, b]
    for _ in range(2, r + 1):
        f, g = g, [x - c * y for x, y in zip(g + [0], [0, 0] + f)]
    return g


def mod_test(r, p):
    assert all(p % d not in (1, d - 1) and d % p for d in (r, r + 1))
    # Enumerate monic irreducible factors of degrees one and two.
    squares = {x * x % p for x in range(p)}
    linear = [[1, x] for x in range(p)]
    quads = [
        [1, -t, u]
        for t in range(p)
        for u in range(p)
        if (t * t - 4 * u) % p not in squares
    ]

    def divide(f, g):
        a = f.copy()
        for i in range(len(f) - len(g) + 1):
            t = a[i]
            for j in range(1, len(g)):
                a[i + j] = (a[i + j] - g[j] * t) % p
        return a[: 1 - len(g)] if not any(a[1 - len(g) :]) else None

    split = 0
    survivors = 0
    for c in range(1, p):
        f = [x % p for x in recurrence(r, c, c)]
        ls = set(range(p))
        A = 2 * r + 1
        b = 2 * r * c + 2 * r + 2
        for g in linear + quads:
            while len(f) >= len(g):
                h = divide(f, g)
                if h is None:
                    break
                f = h
                if len(g) == 3:
                    t, u = -g[1], g[2]
                    ls = {
                        l
                        for l in ls
                        if (
                            (b * l - A * (c * l * l + 1)) * (u + 4 * c)
                            + (4 * A * c * l - b * (c * l * l + 1)) * t
                        )
                        % p
                        == 0
                    }
        if len(f) == 1:
            split += 1
            survivors += len(ls)
    print(f"r={r} p={p} fully factored ratios={split} surviving pairs={survivors}")
    assert survivors == 0


def pair_coefficients(r, a):
    # Newton sums for roots of the normalized polynomial, then for pair products.
    f = recurrence(r, a, 1)
    n = r * (r - 1) // 2
    sums = [0]
    for j in range(1, 2 * n + 1):
        val = j * f[j] if j <= r else 0
        sums.append(-val - sum(f[h] * sums[j - h] for h in range(1, min(r, j - 1) + 1)))
    ps = [0]
    for j in range(1, n + 1):
        value = sums[j] ** 2 - sums[2 * j]
        assert value % 2 == 0
        ps.append(value // 2)
    out = [1]
    for j in range(1, n + 1):
        value = -sum(out[j - i] * ps[i] for i in range(1, j + 1))
        assert value % j == 0
        out.append(value // j)
    return out


def evaluate(coeffs, x):
    val = 0
    for b in coeffs:
        val = val * x + b
    return val


def roots(a, b, c):
    """All rational roots of a X^2+b X+c, not identically zero."""
    if a == 0:
        assert b or c
        return {Q(-c, b)} if b else set()
    d = b * b - 4 * a * c
    if d < 0:
        return set()
    w = Q(isqrt(d.numerator), isqrt(d.denominator))
    if w * w != d:
        return set()
    return {Q(-b + w, 2 * a), Q(-b - w, 2 * a)}


def polynomial_gcd(f, g):
    f = list(map(Q, f))
    g = list(map(Q, g))
    while g:
        while f and len(f) >= len(g):
            q = f[0] / g[0]
            for i, t in enumerate(g):
                f[i] -= q * t
            while f and f[0] == 0:
                f.pop(0)
        f, g = g, f
    return [x / f[0] for x in f]


def small_pairs(r):
    coeffs = [pair_coefficients(r, a) for a in range(3)]
    count = 0
    for j in range(-8 * r + 1, 8 * r):
        if j == 0:
            continue
        z = Q(j, 2 * r)
        u, v, w = [evaluate(h, z) for h in coeffs]
        # Interpolate at c=0,1,4. The degree is at most two.
        a = (w - 4 * v + 3 * u) / 12
        b = v - u - a
        for c in roots(a, b, u):
            if not 0 < c < 1:
                continue
            count += 1
            K, L = c.numerator, c.denominator
            P = z * K * L
            f = recurrence(r, K, K * L)
            g = [v * P**i for i, v in enumerate(reversed(f))]
            h = polynomial_gcd(f, g)
            assert len(h) == 3 and h[2] == P
            T = -h[1]
            A, B, D = 2 * r + 1, 2 * r * K + (2 * r + 2) * L, 4 * K * L
            left = A * (P + D) + B * T
            right = B * (P + D) + A * D * T
            assert not any(
                m > 0 and m.denominator == 1 for m in roots(K * L * left, -right, left)
            )
    print(
        f"r={r} candidate product and ratio pairs={count}, positive integral scales=0"
    )
    assert count == {3: 8, 4: 20, 5: 1, 6: 1}[r]


def descent(a, b):
    def possible(d, n):
        squares = {x * x % n for x in range(n)}
        return any(
            (d * u**4 + a * u * u * v * v + (b // d) * v**4) % n in squares
            for u in range(n)
            for v in range(n)
            if gcd(gcd(u, v), n) == 1
        )

    classes = []
    for d in range(-abs(b), abs(b) + 1):
        if not d or b % d:
            continue
        if any(d % (j * j) == 0 for j in range(2, isqrt(abs(d)) + 1)):
            continue
        if d < 0 and b > 0 and (a < 0 or a * a < 4 * b):
            continue
        if all(possible(d, n) for n in (64, 9, 25)):
            classes.append(d)
    return classes


def curves():
    for a, b, moduli in [(-11, 32, (3, 5)), (7, 1, (7, 11)), (14, 4, (7, 13))]:
        original = descent(a, b)
        dual = descent(-2 * a, a * a - 4 * b)
        assert len(original) * len(dual) <= (8 if a == 14 else 4)
        counts = []
        for p in moduli:
            assert 16 * b * b * (a * a - 4 * b) % p
            counts.append(
                1
                + sum(
                    (x * (x * x + a * x + b) - y * y) % p == 0
                    for x in range(p)
                    for y in range(p)
                )
            )
        print(f"E({a},{b}) classes {original} dual {dual} reductions {counts}")
        assert counts == {-11: [6, 6], 7: [8, 16], 14: [8, 20]}[a]


def double_x(x):
    return (x * x - 4) ** 2 / (4 * x * (x * x + 14 * x + 4))


def height_candidates():
    possible = []
    small = []
    for s in range(1, isqrt(800) + 1):
        b = s * s
        for a in range(-800, 801):
            if a == 0 or gcd(a, b) > 1:
                continue
            val = a * b * (a * a + 14 * a * b + 4 * b * b)
            if val < 0 or isqrt(val) ** 2 != val:
                continue
            possible.append((a, b))
            x = Q(a, b)
            for _ in range(3):
                x = double_x(x)
            h = max(abs(x.numerator), x.denominator)
            if h < 2**60:
                assert 2**51 < h < 2**53
                small.append((a, b))
            else:
                assert h > 2**100
    assert small == [(-4, 1), (-1, 1)]
    print(
        f"Nonzero x of height at most 800 {possible}, small after three doublings {small}"
    )


def multiples():
    # Compute nP, including the first doubling by a tangent.
    x, y = Q(-1), Q(3)
    seen = set()
    for i in range(1, 51):
        assert y * y == x * (x * x + 14 * x + 4)
        if x not in (-1, -4, 0):
            c = (
                (x * x - 4) ** 2
                * (x * x + 14 * x + 4)
                / (8 * x * (x + 1) ** 2 * (x + 4) ** 2)
            )
            if 0 < c < 1:
                assert c not in seen
                seen.add(c)
        slope = (3 * x * x + 28 * x + 4) / (2 * y) if i == 1 else (y - 3) / (x + 1)
        X = slope * slope - 14 - x + 1
        x, y = X, slope * (x - X) - y
    print(f"First 50 multiples, {len(seen)} ratios in (0,1), no repeated ratio")


if __name__ == "__main__":
    for r, p in [
        (7, 53),
        (8, 5),
        (9, 7),
        (10, 3),
        (11, 5),
        (12, 17),
        (23, 5),
        (24, 11),
    ]:
        mod_test(r, p)
    for r in range(3, 7):
        small_pairs(r)
    curves()
    height_candidates()
    multiples()
