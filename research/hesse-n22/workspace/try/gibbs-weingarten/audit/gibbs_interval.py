"""Independent dyadic enclosures for finite Haar Gibbs integrals."""

from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial, isqrt
from fractions import Fraction


SCALE = 1 << 192


def ceil_div(n, d):
    return -(-n // d)


class I:
    """Closed interval with endpoints in 2^-192 Z."""

    def __init__(self, value=0):
        if isinstance(value, int):
            self.lo = self.hi = value * SCALE
            return
        value = Fraction(value)
        self.lo = value.numerator * SCALE // value.denominator
        self.hi = ceil_div(value.numerator * SCALE, value.denominator)

    @classmethod
    def raw(cls, lo, hi):
        interval = object.__new__(cls)
        interval.lo, interval.hi = lo, hi
        return interval

    def __add__(self, other):
        other = as_i(other)
        return I.raw(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I.raw(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -as_i(other)

    def __rsub__(self, other):
        return as_i(other) + -self

    def __mul__(self, other):
        if isinstance(other, int):
            return I.raw(self.lo*other, self.hi*other) if other >= 0 else -self * (-other)
        other = as_i(other)
        if self.lo >= 0 and other.lo >= 0:
            return I.raw(self.lo*other.lo//SCALE, ceil_div(self.hi*other.hi,SCALE))
        products = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I.raw(min(products) // SCALE, ceil_div(max(products), SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, int):
            if other > 0:
                return I.raw(self.lo // other, ceil_div(self.hi, other))
            if other < 0:
                return -self / (-other)
        other = as_i(other)
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("division by an interval containing zero")
        reciprocal = I.raw(SCALE**2 // other.hi, ceil_div(SCALE**2, other.lo))
        return self * reciprocal

    def __rtruediv__(self, other):
        return as_i(other) / self

    def __pow__(self, count):
        if count < 0:
            return 1 / self**(-count)
        result, base = I(1), self
        while count:
            if count & 1:
                result *= base
            count //= 2
            if count:
                base *= base
        return result

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("square root of an interval with negative lower bound")
        lo = isqrt(self.lo * SCALE)
        hi = isqrt(self.hi * SCALE)
        return I.raw(lo, hi + (hi * hi != self.hi * SCALE))

    def lower(self):
        return I.raw(self.lo, self.lo)

    def upper(self):
        return I.raw(self.hi, self.hi)

    def nonnegative(self):
        assert self.hi >= 0
        return I.raw(max(0, self.lo), self.hi)

    def contains_zero(self):
        return self.lo <= 0 <= self.hi

    def __repr__(self):
        if max(abs(self.lo), abs(self.hi)).bit_length() > 1200:
            return f"[bits {self.lo.bit_length() - 192}, {self.hi.bit_length() - 192}]"
        return f"[{self.lo / SCALE:.12g}, {self.hi / SCALE:.12g}]"


def as_i(value):
    return value if isinstance(value, I) else I(value)


@lru_cache(maxsize=8192)
def exp_point(raw):
    """Enclose exp(raw / SCALE) using a positive series on [0, 1]."""
    if raw < 0:
        return 1 / exp_point(-raw)
    shifts = max(0, raw.bit_length() - SCALE.bit_length() + 1)
    x = I.raw(raw >> shifts, ceil_div(raw, 1 << shifts))
    total, term = I(1), I(1)
    for n in range(1, 45):
        term = term * x / n
        total += term
    # The remainder for x <= 1 is at most 2/45!.
    total = I.raw(total.lo, total.hi + ceil_div(2 * SCALE, factorial(45)))
    return total**(1 << shifts)


def exp(value):
    value = as_i(value)
    return I.raw(exp_point(value.lo).lo, exp_point(value.hi).hi)


class C:
    def __init__(self, real=0, imag=0):
        self.re, self.im = as_i(real), as_i(imag)

    def __add__(self, other):
        other = as_c(other)
        return C(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.re, -self.im)

    def __sub__(self, other):
        return self + -as_c(other)

    def __mul__(self, other):
        other = as_c(other)
        return C(self.re * other.re - self.im * other.im, self.re * other.im + self.im * other.re)

    __rmul__ = __mul__

    def __truediv__(self, real):
        return C(self.re / real, self.im / real)

    def conj(self):
        return C(self.re, -self.im)

    def abs2(self):
        return (self.re**2 + self.im**2).nonnegative()


def as_c(value):
    return value if isinstance(value, C) else C(value)


def add(left, right):
    return [[a + b for a, b in zip(ar, br)] for ar, br in zip(left, right)]


def sub(left, right):
    return [[a - b for a, b in zip(ar, br)] for ar, br in zip(left, right)]


def scale(matrix, scalar):
    return [[value * scalar for value in row] for row in matrix]


def trace(matrix):
    return sum(row[i].re for i, row in enumerate(matrix))


def eye(d):
    return [[C(int(i == j)) for j in range(d)] for i in range(d)]


def outer(vector):
    return [[a * b.conj() for b in vector] for a in vector]


def normalize_weights(weights):
    total = sum(weights)
    return [w / total for w in weights]


def normalize_costs(c, costs):
    d = len(costs[0])
    total = sum(w * trace(a) for w, a in zip(c, costs))
    assert total.lo > 0
    return [scale(a, d / total) for a in costs]


def inertia(matrix, x):
    """Return the exact count below x when interval LDL pivots certify it."""
    a = [row.copy() for row in matrix]
    negative = 0
    for k in range(len(a)):
        pivot = a[k][k].re - I.raw(x, x)
        if pivot.contains_zero():
            return None
        negative += pivot.hi < 0
        for i in range(k + 1, len(a)):
            for j in range(k + 1, i + 1):
                a[i][j] = a[i][j] - a[i][k] * a[j][k].conj() / pivot
    return negative


def spectrum(matrix, lower, upper):
    """Dyadic bisection of Hermitian eigenvalues by certified inertia."""
    tests = {}
    answer = []
    width = SCALE >> 37
    for i in range(len(matrix)):
        lo, hi = lower.lo, upper.hi
        while hi - lo > width:
            span = hi - lo
            for numerator, denominator in ((1, 2), (3, 8), (5, 8), (1, 4), (3, 4)):
                mid = lo + span * numerator // denominator
                if mid not in tests:
                    tests[mid] = inertia(matrix, mid)
                count = tests[mid]
                if count is not None:
                    break
            else:
                break
            if count <= i:
                lo = mid
            else:
                hi = mid
        answer.append(I.raw(lo, hi))
    return answer


def sphere_mgf(eigenvalues):
    """E exp(sum lambda_i T_i), where T is uniform on the simplex."""
    d = len(eigenvalues)
    shift = min(e.lo for e in eigenvalues)
    shifted = [(e - I.raw(shift, shift)).nonnegative() for e in eigenvalues]
    maximum = I.raw(max(e.hi for e in shifted), max(e.hi for e in shifted))
    if maximum.hi == 0:
        return exp(I.raw(shift, shift))
    if maximum.hi > 96 * SCALE:
        # A cap where the coordinate for the largest eigenvalue is >= 1-1/L.
        width = 1 / maximum
        floor = max(e.lo for e in shifted)
        cap = exp(I.raw(floor, floor) * (1 - width)) * width**(d - 1)
        return exp(I.raw(shift, shift)) * I.raw(cap.lo, exp(maximum).hi)
    n = ceil_div(3 * maximum.hi, SCALE) + 34
    # Generate h_m(lambda_i/maximum) using (1-xz)^-1.
    complete = [I(1)] + [I(0)] * n
    for eigenvalue in shifted:
        unit = eigenvalue / maximum
        for m in range(1, n + 1):
            complete[m] = complete[m] + unit * complete[m - 1]
    total, prefactor, ordinary = I(1), I(1), I(1)
    for m in range(1, n + 1):
        prefactor = prefactor * maximum / (d + m - 1)
        ordinary = ordinary * maximum / m
        total += prefactor * complete[m]
    # The remainder is bounded by 2 * maximum^(n+1)/(n+1)!.
    tail = ordinary * maximum * 2 / (n + 1)
    return exp(I.raw(shift, shift)) * I.raw(total.lo, total.hi + tail.hi)


def nth_root(value, n):
    """Dyadic enclosing positive nth root by integer bisection."""
    if n == 1:
        return value
    def floor_root(integer):
        integer *= SCALE**(n - 1)
        if not integer:
            return 0, True
        x = 1 << ceil_div(integer.bit_length(), n)
        while True:
            new = ((n - 1) * x + integer // x**(n - 1)) // n
            if new >= x:
                return x, x**n == integer
            x = new

    low, _ = floor_root(value.lo)
    high, exact = floor_root(value.hi)
    return I.raw(low, high + (not exact))


class Gibbs:
    """Replayable finite-tuple interval using exact diagonal and singleton binary terms."""

    def __init__(self, weights, costs):
        self.c = weights
        self.cost = costs
        self.d = len(costs[0])
        self.s = [trace(a) for a in costs]
        self.pairs = {}
        self.rows = {}

    def pair_spectrum(self, a, b):
        if a > b:
            return [-e for e in reversed(self.pair_spectrum(b, a))]
        key = (a, b)
        if key not in self.pairs:
            self.pairs[key] = spectrum(sub(self.cost[a], self.cost[b]), -self.s[b], self.s[a])
        return self.pairs[key]

    @lru_cache(maxsize=8192)
    def one(self, a, b, beta, count):
        return nth_root(sphere_mgf([beta * count * e for e in self.pair_spectrum(a, b)]), count)

    def base(self, beta):
        if beta in self.rows:
            return self.rows[beta]
        d, s = self.d, self.s
        rows = []
        for labels in combinations_with_replacement(range(len(s)), d):
            counts = {i: labels.count(i) for i in dict.fromkeys(labels)}
            ways = factorial(d)
            for count in counts.values():
                ways //= factorial(count)
            sum_s = sum(s[i] for i in labels)
            if len(counts) == 1:
                interval = exp(-beta * sum_s / d)
            else:
                lower = exp(-beta * sum_s / d)
                uppers = []
                best = I(0)
                for anchor, count in counts.items():
                    terms = d - count
                    bound = exp(-beta * s[anchor])
                    for label, times in counts.items():
                        if label != anchor:
                            bound *= self.one(anchor, label, beta, terms)**times
                    if terms == 1:
                        best = bound
                        break
                    uppers.append(bound.hi)
                interval = best if best.hi else I.raw(lower.lo, min(uppers))
            interval = I.raw(interval.lo, min(interval.hi, SCALE))
            assert interval.lo <= interval.hi
            rows.append((labels, ways, sum_s, interval))
        self.rows[beta] = rows
        return rows

    def weighted_terms(self, beta, law):
        weights = self.c if law == "frame" else [c*s for c,s in zip(self.c,self.s)] if law == "trace" else law
        assert all(w.lo > 0 for w in weights)
        w = normalize_weights(weights)
        grouped = {}
        for labels, ways, sum_s, interval in self.base(beta):
            mass = I(ways)
            for i in labels:
                mass *= w[i]
            key = (sum_s.lo,sum_s.hi)
            grouped[key] = grouped.get(key,I(0)) + mass*interval
        return tuple((I.raw(*key),mass) for key,mass in grouped.items())

    def partition_terms(self, beta, visibility, terms):
        t = (I(1) - as_i(visibility)) / self.d
        return sum(mass*exp(beta*t*sum_s) for sum_s,mass in terms)

    def partition(self, beta, visibility, law):
        return self.partition_terms(beta, visibility, self.weighted_terms(beta,law))

    def threshold(self, beta, terms):
        """Enclose the partition threshold on a 0.001 grid using monotonicity."""
        # Jensen gives Z_0 >= 1. At visibility 1, PSD and the positive mass
        # on the constant-label terms give Z_1 < 1.
        bounds = []
        for test in (lambda z: z.lo >= SCALE, lambda z: z.hi >= SCALE):
            lo, hi = 0, 1000
            while hi - lo > 1:
                mid = (lo + hi) // 2
                value = self.partition_terms(beta,Fraction(mid,1000),terms)
                if test(value):
                    lo = mid
                else:
                    hi = mid
            bounds.append(lo if not bounds else hi)
        return [str(Fraction(i,1000)) for i in bounds]
