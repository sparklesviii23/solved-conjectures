"""Finite arithmetic checks only."""
from fractions import Fraction


for r in range(1, 257):
    sphere = 3 * 2**(r-1)
    assert 1 + sum(3*2**i for i in range(r)) == 3*2**r - 2
    assert sphere * Fraction(2, 3 * 2**r) == 1
for d in range(32):
    for projection in range(d+1):
        # The path is indexed by the integers with the origin at o.
        distance = lambda j: d - projection + abs(j - projection)
        assert distance(0) == d
        for r in range(d + 1, 128):
            j = projection + r - (d - projection)
            assert distance(j) == r
            assert j + (-1)**j != j - (-1)**j
print("Sphere and volume formulas through radius 256")
print("Integer path intersections through radius 127, root distances 0 through 31")
