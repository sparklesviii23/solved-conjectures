"""Rational checks on the peaking functions and the basis schedule."""
from fractions import Fraction as Q


def u(t):
    return ((1-t*t)/(1+t*t), 2*t/(1+t*t))


grid = [Q(0)] + [Q(1, m+1) for m in range(1, 129)]
points = [u(t) for t in grid]
for i, (a, b) in enumerate(points):
    for j, (c, d) in enumerate(points):
        assert (a*c+b*d == 1) if i == j else (abs(a*c+b*d) < 1)
print("Peak comparisons:", len(points)**2)
for j in range(2, 20):
    for k in range(100):
        m = 2**(j-2)*(2*k+1)
        assert 2+(m & -m).bit_length()-1 == j
print("Checked 100 occurrences of each basis index 2 through 19.")
