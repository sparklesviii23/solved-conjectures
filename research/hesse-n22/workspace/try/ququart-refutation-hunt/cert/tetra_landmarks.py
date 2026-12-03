"""Exact outward rational brackets for the tetrahedral calibration proofs."""

from fractions import Fraction
from math import isqrt


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Fraction(lo)
        self.hi = self.lo if hi is None else Fraction(hi)
        assert self.lo <= self.hi

    @staticmethod
    def enclose(x):
        return x if isinstance(x, Interval) else Interval(x)

    def __add__(self, other):
        other = self.enclose(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -self.enclose(other)

    def __rsub__(self, other):
        return self.enclose(other) + -self

    def __mul__(self, other):
        other = self.enclose(other)
        products = [x * y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.enclose(other)
        assert other.lo * other.hi > 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return self.enclose(other) / self

    def sqrt(self):
        assert self.lo >= 0
        scale = 10**30
        lo = isqrt(int(self.lo * scale * scale))
        hi = isqrt(int(self.hi * scale * scale)) + 1
        return Interval(Fraction(lo, scale), Fraction(hi, scale))


def verify():
    x = 1 / Interval(3).sqrt()
    h = (1 - x * x).sqrt()
    triple = 1 + 2 * Interval(2).sqrt() / 3
    b = Fraction(-4, 5)
    for d, expected in ((3, "0.79845220447136"), (4, "0.78558330492978")):
        ell = d - 2
        k = 2 * (d - 1) - ell * (1 - x)
        linear = 2 * k - 2 * ell * h * h
        q = (linear - (linear * linear - 4 * k * k * x * x).sqrt()) / (2 * k * k)
        p = ell * q
        v = 1 - d * q
        g = (1 - x + h / (1 - 2 * p).sqrt()) / 2
        T = 2 * (1 - (d - 1) * q) + 2 * p * g
        assert Fraction(expected) < v.lo <= v.hi < Fraction(expected) + Fraction(1, 10**14)
        assert q.lo > 0 and (1 - k * q).lo > 0 and (1 - 2 * p).lo > 0
        assert (x / (1 + x) - p).lo > 0 and 0 < g.lo <= g.hi < 1
        assert ((triple - Fraction(1, 3)) / 2 - g).lo > 0
        assert (T + 2 * b).lo > max(0, 1 + b)
        assert (T - 1 - g).lo > 0
        assert (T + 2 * b - (triple + g + 3 * b)).lo > 0
        assert (2 * (1 - Fraction(1, d)) - 2 * ell * g / d).lo > 0
        if d == 4:
            assert (T + 2 * b - (2 + 2 * g + 4 * b)).lo > 0
            # Direct sum: counts (1,3), (3,1), (0,4), and (4,0).
            assert (2 * T - (1 + triple + g)).lo > 0
            assert (2 * T - (2 + 2 * g)).lo > 0
            assert (3 - 2 * g).lo > 0
            assert (1 - 2 * q).lo > 0
        print(f"Tetrahedron with {ell} sharp flag(s), d={d}: [{expected}, +1e-14]")
    print("Tetrahedron direct sum and coarse rank-2 flag, d=4: [0.78558330492978, +1e-14]")


if __name__ == "__main__":
    verify()
