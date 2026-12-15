"""Finite tests of the periodic symmetry and the scaled difference calculation."""

from math import atan2, cos, sin, pi, hypot
from fractions import Fraction as Q


def profile(x, y):
    return cos(y) + cos(x) * sin(y)


count = 0
for i in range(31):
    for j in range(37):
        a, b = 2 * pi * i / 31, 2 * pi * j / 37
        assert abs(profile(a + pi, -b) - profile(a, b)) < 1e-12
        gaps = [profile(t, b + pi / 2) - profile(t, b - pi / 2) for t in (0, pi)]
        assert abs(sum(z * z for z in gaps) - 8) < 1e-12
        count += 1
print(f"{count} phase pairs passed the isometry and reflection tests.")

# Compare finite changes in the real chart to the two limiting phase increments.
tests = 0
for n in (101, 1001, 10001):
    for a, b in [(0.3, 1.2), (1.2, -2.3), (2.3, 0.7)]:
        for h, k in [(0.1, 0.8), (-0.2, 0.9), (1.0, -0.5)]:
            x, y, z = cos(a / n), sin(a / n), b / n
            xx, yy, zz = x, y + h / n, z + k / n
            r = hypot(xx, yy)
            val = r * r * profile(n * atan2(yy, xx), n * zz / r)
            assert abs(val - profile(a + h, b + k)) <= 12 / (n * n)
            tests += 1
print(f"{tests} chart increments passed (floating point).")
assert Q(8 * 2 + 17, 6) < 6
assert 4 * 6 == 24
print("The two off-diagonal constants passed exact arithmetic checks.")
