"""Finite line averages of the absolute value, in rational arithmetic."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O.")


def average(x, v):
    return ((x+v)*abs(x+v)-(x-v)*abs(x-v))/(4*v)


count = 0
for i, j, k in product(range(-12, 13), range(1, 9), range(-5, 6)):
    x, v, h = Q(i, 4), Q(j, 4), Q(k, 16)
    f = average(x, v)
    slope = min(1, max(-1, x/v))
    assert f >= abs(x)
    assert f == (abs(x) if abs(x) >= v else (x*x+v*v)/(2*v))
    error = average(x+h, v)-f-slope*h
    assert 0 <= error <= h*h/(2*v)
    count += 1
print(count, "absolute-value averages and first-order remainder bounds checked.")
