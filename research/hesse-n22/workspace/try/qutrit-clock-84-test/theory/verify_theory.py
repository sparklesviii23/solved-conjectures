"""Exact rational interval checks for the phased-SIC clock calculation."""
from fractions import Fraction as F
from functools import reduce
from math import isqrt


class Interval:
    def __init__(self, lower, upper=None):
        self.lower = F(lower)
        self.upper = self.lower if upper is None else F(upper)
        assert self.lower <= self.upper

    @staticmethod
    def wrap(value):
        return value if isinstance(value, Interval) else Interval(value)

    def __add__(self, other):
        other = self.wrap(other)
        return Interval(self.lower + other.lower, self.upper + other.upper)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.upper, -self.lower)

    def __sub__(self, other):
        return self + (-self.wrap(other))

    def __rsub__(self, other):
        return self.wrap(other) - self

    def __mul__(self, other):
        other = self.wrap(other)
        products = [a * b for a in (self.lower, self.upper)
                    for b in (other.lower, other.upper)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.wrap(other)
        assert other.lower * other.upper > 0
        return self * Interval(1 / other.upper, 1 / other.lower)

    def __rtruediv__(self, other):
        return self.wrap(other) / self

    def sqrt(self):
        assert self.lower >= 0
        scale = 10**20
        lower = self.lower * scale * scale
        upper = self.upper * scale * scale
        return Interval(F(isqrt(lower.numerator // lower.denominator), scale),
                        F(1 + isqrt(upper.numerator // upper.denominator), scale))

    def within(self, lower, upper):
        assert F(lower) < self.lower and self.upper < F(upper)


class Complex:
    def __init__(self, real, imag=0):
        self.real = Interval.wrap(real)
        self.imag = Interval.wrap(imag)

    def __add__(self, other):
        return Complex(self.real + other.real, self.imag + other.imag)

    def __neg__(self):
        return Complex(-self.real, -self.imag)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        a, b = self.real, self.imag
        c, d = other.real, other.imag
        return Complex(a * c - b * d, a * d + b * c)

    def __truediv__(self, other):
        return Complex(self.real / other, self.imag / other)

    def conjugate(self):
        return Complex(self.real, -self.imag)

    def norm_squared(self):
        return self.real * self.real + self.imag * self.imag


def sum_complex(values):
    return reduce(lambda left, right: left + right, values, Complex(0))


def determinant(matrix):
    return sum_complex(matrix[0][column] * cofactor(matrix, 0, column)
                       for column in range(3))


def cofactor(matrix, row, column):
    ij = [index for index in range(3) if index != row]
    kl = [index for index in range(3) if index != column]
    minor = (matrix[ij[0]][kl[0]] * matrix[ij[1]][kl[1]]
             - matrix[ij[0]][kl[1]] * matrix[ij[1]][kl[0]])
    return minor if (row + column) % 2 == 0 else -minor


def check_polar_representatives(cosine, sqrt_three):
    omega = Complex(F(-1, 2), sqrt_three / 2)
    zero, one = Complex(0), Complex(1)
    one_over_sqrt_two = 1 / Interval(2).sqrt()
    s = (4 + 4 * cosine).sqrt()
    q = (1 + 4 * cosine) / 2
    r = Interval(F(3, 8)).sqrt()
    for missing in (1, 2):
        last_column = [one, one, one]
        last_column[missing] = zero
        columns = [[zero, one, one], [zero, one, omega], last_column]
        columns = [[entry * Complex(one_over_sqrt_two) for entry in column]
                   for column in columns]
        gram = [[sum_complex(columns[row][k].conjugate() * columns[col][k]
                             for k in range(3))
                 for col in range(3)] for row in range(3)]
        determinant(gram).real.within("0.374999999", "0.375000001")
        shifted = [[entry + Complex(q if row == col else 0)
                    for col, entry in enumerate(line)] for row, line in enumerate(gram)]
        shifted_det = determinant(shifted).real
        root = [[Complex(s if row == col else 0)
                 - cofactor(shifted, col, row) * Complex(s * q - r) / shifted_det
                 for col in range(3)] for row in range(3)]
        inverse_root = [[(Complex(q if row == col else 0)
                          - Complex(s) * root[row][col] + gram[row][col]) / r
                         for col in range(3)] for row in range(3)]
        polar = [[sum_complex(columns[k][row] * inverse_root[k][col]
                              for k in range(3))
                  for row in range(3)] for col in range(3)]

        coordinates = []
        for col, vector in enumerate(polar):
            intended_row = missing if col == 2 else 0
            population = [entry.norm_squared() for entry in vector]
            coherence = [vector[(x + 1) % 3] * vector[(x + 2) % 3].conjugate()
                         for x in range(3)]
            h = coherence[intended_row]
            if col == 1:
                h = h * omega
            q_intended = population[intended_row]
            if col == 2:
                q_intended.within("0.003", "0.004")
                h.real.within("0.363", "0.365")
                h.imag.within("-0.001", "0.001")
                coherence_limit = F("0.054")
            else:
                q_intended.within("0.080", "0.081")
                h.real.within("0.402", "0.404")
                h.imag.within("-0.220", "0.220")
                coherence_limit = F("0.202")
            for x in range(3):
                if x != intended_row:
                    assert population[x].lower > q_intended.upper
                    assert coherence[x].norm_squared().upper < coherence_limit**2
            assert sqrt_three.upper * max(-h.imag.lower, h.imag.upper) < h.real.lower
            projected = cosine.lower * h.real.lower - F("0.343") * max(-h.imag.lower, h.imag.upper)
            assert projected > coherence_limit
            coordinates.append((q_intended, h.real))
        q_average = sum(coordinate[0] for coordinate in coordinates) / 3
        h_average = sum(coordinate[1] for coordinate in coordinates) / 3
        (q_average - (9 - 8 * cosine) / 27).within("-1e-12", "1e-12")
        (h_average - (3 + 8 * cosine) / 27).within("-1e-12", "1e-12")


def verify():
    cosine = Interval("0.939692620785908384", "0.939692620785908385")

    def polynomial(c):
        return 8 * c**3 - 6 * c - 1

    assert cosine.lower > F(1, 2)
    assert polynomial(cosine.lower) < 0 < polynomial(cosine.upper)
    assert (1 - cosine * cosine).sqrt().upper < F("0.343")
    sqrt_three = Interval(3).sqrt()
    h2 = (3 + 8 * cosine) / 27
    q2 = (9 - 8 * cosine) / 27
    q3 = F(1, 9)
    t3 = (1 + 4 * cosine) / 6
    t3.within("0.79312841", "0.79312842")
    assert t3.lower > F(3, 4)
    assert q2.upper < q3 and q2.lower > 0
    assert ((1 - 3 * q2) / 2 - h2).lower > 0
    a_max = (F(4, 9) - h2) / (q3 - q2)
    vmax = (h2 + a_max * (F(1, 3) - q2)) / (F(1, 2) + a_max / 3)
    vmax.within("0.80124444", "0.80124445")
    assert (a_max * cosine).upper < F(23, 25)
    for penalty in (F(1, 2), F(23, 25)):
        lower_support = 3 * cosine * h2 - 3 * penalty * q2
        B = (sqrt_three - 1) / 4 + 3 * penalty / 2
        bounds = (Interval(1 - penalty),
                  F(1, 2) + Interval(F(1, 2)).sqrt() - penalty / 2,
                  sqrt_three / 2 + ((B * B + F(1, 2)).sqrt() - B) / 2)
        assert all(bound.upper < lower_support.lower for bound in bounds)
    check_polar_representatives(cosine, sqrt_three)

    # The extended ray-polar bound succeeds for the two examples in the note.
    unequal = 3 * (1 + Interval(F(21, 25)).sqrt()) / 2 - 2
    favorable = (Interval(F(9, 5)).sqrt() + 2 * Interval(F(3, 5)).sqrt()) / 3
    assert unequal.lower > F(3, 4)
    assert (3 * favorable * favorable - 2).lower > F(3, 4)
    print("Phased SIC: exact clock curve, endpoints, and singular completion bounds checked")
    print("Extended triple: exact unequal-overlap and favorable-phase examples checked")


if __name__ == "__main__":
    verify()
