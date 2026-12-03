"""Exact endpoint check for one label carrying most of the trace excess."""
from fractions import Fraction as F


def verify():
    v = F(143, 200)
    alpha, q = (1-v)/3, F(81649, 100000)
    beta = (1-q)/2
    excess_limit = F(7, 100)
    floor = F(87, 10000)
    assert q*q < F(2, 3) and alpha > beta
    endpoints = (1/F(33, 50)-1-excess_limit, 1/F(8, 25)-1)
    for t in endpoints:
        constant = 3*alpha-2*beta-q*v-3*q*alpha*t-3*q*(1-2*alpha)*excess_limit
        radical_squared = 12*q*v*alpha*(1+q)*t
        assert t > 0 and floor > constant and radical_squared > (floor-constant)**2
    print("One distinguished trace, other weighted excess <= 7/100:",
          "middle surplus / minimum trace > 87/10000, every weight and ray geometry.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    verify()
