"""Exact implementation and a small independent divisor enumeration."""

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from random import Random


@dataclass(frozen=True)
class Z:
    x: int
    y: int = 0

    def __add__(a, b):
        return Z(a.x + b.x, a.y + b.y)

    def __sub__(a, b):
        return Z(a.x - b.x, a.y - b.y)

    def __rmul__(a, c):
        return Z(c * a.x, c * a.y)

    def __mul__(a, b):
        return Z(a.x * b.x - h * a.y * b.y, a.x * b.y + a.y * b.x + a.y * b.y)

    def bar(a):
        return Z(a.x + a.y, -a.y)

    def norm(a):
        return a.x * a.x + a.x * a.y + h * a.y * a.y

    def rem(a, b):
        z = a * b.bar()
        m = b.norm()
        q = Z((2 * z.x + m) // (2 * m), (2 * z.y + m) // (2 * m))
        return a - b * q

    def div(a, b):
        z = a * b.bar()
        m = b.norm()
        if z.x % m or z.y % m:
            return None
        return Z(z.x // m, z.y // m)

    def roots(a):
        l = isqrt(a.norm())
        if l * l != a.norm():
            return set()
        tr = 2 * a.x + a.y
        x = isqrt(2 * l + tr)
        y = isqrt((2 * l - tr) // d)
        return {
            b
            for u in (-x, x)
            for v in (-y, y)
            if (u - v) % 2 == 0 and (b := Z((u - v) // 2, v)) * b == a
        }


zero = Z(0)
one = Z(1)
om = Z(0, 1)


def inverse(r, s):
    cols = [(r, one), (r * om, om), (s, zero), (s * om, zero)]
    for i, coord in enumerate((lambda a: a.x, lambda a: a.y)):
        for j in range(i + 1, 4):
            while coord(cols[j][0]):
                q = coord(cols[i][0]) // coord(cols[j][0])
                v, u = cols[i], cols[j]
                cols[i], cols[j] = u, (v[0] - q * u[0], v[1] - q * u[1])
        a, b = cols[i]
        sign = coord(a)
        if abs(sign) != 1:
            return None
        cols[i] = sign * a, sign * b
    R = cols[0][1] - cols[0][0].y * cols[1][1]
    assert (r * R - one).rem(s) == zero
    return R.rem(s)


def reduce_basis(basis, X, Y):
    def dot(u, v):
        a, b = u
        c, e = v

        def pair(a, c):
            z = a * c.bar()
            return 2 * z.x + z.y

        return X * X * pair(a, c) + Y * Y * pair(b, e)

    while True:
        mu = [[Fraction(0)] * 4 for _ in range(4)]
        g = []
        for i, v in enumerate(basis):
            for j in range(i):
                mu[i][j] = (
                    Fraction(dot(v, basis[j]))
                    - sum(mu[i][l] * mu[j][l] * g[l] for l in range(j))
                ) / g[j]
            g.append(Fraction(dot(v, v)) - sum(mu[i][j] ** 2 * g[j] for j in range(i)))
            assert g[i] > 0
            for j in reversed(range(i)):
                q = round(mu[i][j])
                if q:
                    basis[i] = tuple(a - q * b for a, b in zip(basis[i], basis[j]))
                    mu[i][j] -= q
                    for l in range(j):
                        mu[i][l] -= q * mu[j][l]
        for j in range(3):
            if g[j + 1] + mu[j + 1][j] ** 2 * g[j] < Fraction(3, 4) * g[j]:
                basis[j], basis[j + 1] = basis[j + 1], basis[j]
                break
        else:
            assert all(abs(q) <= Fraction(1, 2) for row in mu for q in row)
            return basis[0]


def list_divisors(n, s, r):
    r = r.rem(s)

    def valid(z):
        return (
            z is not None
            and z != zero
            and n.div(z) is not None
            and (z - r).rem(s) == zero
        )

    if s.norm() > 4 * n.norm():
        return [
            v for i in range(-1, 2) for j in range(-1, 2) if valid(v := r + s * Z(i, j))
        ]
    R = inverse(r, s)
    t = n * R * R
    u = t.rem(s)
    basis = [(s, zero), (om * s, zero), (u, one), (om * u, om)]
    H = 1
    while H * H < n.norm():
        H *= 2
    X = 1
    found = []
    while X <= H:
        Y = H // X
        a, b = reduce_basis(basis, X, Y)
        Q = X**2 * a.norm() + Y**2 * b.norm()
        assert 0 < Q and Q**2 <= 2 * d * s.norm() * H**2
        C = ((a - b * t) * r + 2 * b * n * R).rem(s * s)
        m = s.norm() ** 2
        w = C * (s * s).bar()
        for j in range(-10, 11):
            v = w.y + j * m
            if d * v * v > 20 * Q * m:
                continue
            for i in range(-25, 26):
                if (2 * (w.x + i * m) + v) ** 2 + d * v * v > 20 * Q * m:
                    continue
                W = C + s * s * Z(i, j)
                if a == zero:
                    candidates = set() if W == zero else {(b * n).div(W)}
                else:
                    candidates = {
                        (W + z).div(2 * a) for z in (W * W - 4 * a * b * n).roots()
                    }
                for z in candidates:
                    if valid(z) and z.norm() <= X * X < 4 * z.norm():
                        found.append(z)
        X *= 2
    return found


def brute(n, s, r):
    # All |z|<=|n|. Check divisibility and congruence by coordinates.
    def divides(a, b):
        c = b * a.bar()
        return c.x % a.norm() == 0 and c.y % a.norm() == 0

    bound = isqrt(n.norm())
    for y in range(-bound, bound + 1):
        for x in range(-2 * bound, 2 * bound + 1):
            z = Z(x, y)
            if 0 < z.norm() <= n.norm() and divides(s, z - r) and divides(z, n):
                yield z


if __name__ == "__main__":
    rng = Random(4586)
    for d in (19, 43, 67, 163):
        h = (d + 1) // 4
        tests = [
            (Z(15), Z(2), one),
            (one, Z(10**30), one),
            (Z(8), Z(3), Z(2)),
            (Z(7), Z(2), om),
        ]
        while len(tests) < 28:
            n = Z(rng.randrange(-17, 18), rng.randrange(-3, 4))
            s = Z(rng.randrange(1, 8), rng.randrange(-1, 2))
            r = rng.choice((n, one, Z(-1), om, Z(2), Z(1, 1)))
            if (
                n == zero
                or s.norm() ** 3 <= n.norm()
                or inverse(n, s) is None
                or inverse(r, s) is None
            ):
                continue
            tests.append((n, s, r + 10**12 * s * om))
        count = total = 0
        for n, s, r in tests:
            if inverse(n, s) is None or inverse(r, s) is None:
                continue
            result = list_divisors(n, s, r)
            assert len(set(result)) == len(result)
            assert set(result) == set(brute(n, s, r)), (n, s, r, result)
            count += 1
            total += len(result)
        print("d", d, "cases", count, "divisors", total)
        # The polynomial of omega modulo two is x^2+x+1 in each ring.
        # Thus two is prime, with only the units +/-1 to account for.
        n = Z(2**90)
        s = Z(2**30 + 1)
        result = list_divisors(n, s, one)
        expected = {Z((-1) ** i * 2 ** (30 * i)) for i in range(4)}
        assert set(result) == expected and len(result) == 4
        print("d", d, "2^90 with S=2^30+1: four divisors passed.")
