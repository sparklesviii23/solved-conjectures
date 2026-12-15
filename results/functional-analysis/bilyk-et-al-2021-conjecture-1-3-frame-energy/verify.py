"""Exact finite tests for two order comparisons and the great-circle argument."""

from fractions import Fraction as Q
from math import gcd


def powers():
    count = 0
    for q in range(1, 41):
        for m in range(2 * q + 1, 3 * q + 1):
            if gcd(m, q) != 1:
                continue
            p = Q(m, q)
            if q != 1:
                assert m >= 5
            for order in range(1, 81):
                if (order * p).denominator == 1:
                    assert order % q == 0
            c = Q(1)
            for degree in range(1, 81):
                c *= (p - degree + 1) / degree
                if degree % 2 == 0 and degree >= 4:
                    assert c <= 0
            r = p / 2
            assert r * (r - 1) / 2 > 0
            count += 1
    print("Reduced rational exponents tested:", count)


def circle():
    # For p=3 and s=t^2 the tangent expression for L is exactly zero
    # when the two endpoint scalar products have the same sign.
    count = 0
    for u in range(1, 25):
        t = Q(u, 25)
        for a in range(-10, 11):
            for b in range(-10, 11):
                x, y = a + t * b, a - t * b
                value = (abs(x) ** 3 + abs(y) ** 3) / 2
                scaled_derivative = 3 * t * b * (x * abs(x) - y * abs(y)) / 4
                delta = abs(a) ** 3 - value + scaled_derivative
                if x * y >= 0:
                    assert delta == 0
                else:
                    assert abs(delta) <= 4 * max(abs(x), abs(y)) ** 3
                count += 1
    print("Cubic tangent expressions tested:", count)


if __name__ == "__main__":
    powers()
    circle()
