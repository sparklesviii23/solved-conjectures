#!/usr/bin/env python3
"""Exact finite arithmetic checks for the bounded-response supplement."""
from fractions import Fraction as F
from itertools import product


def cutoff(x):
    """C^4 bump, equal to one up to radius 1 and zero at radius 2."""
    u = min(F(1), max(F(0), abs(x) - 1))
    return 1 - (126*u**5-420*u**6+540*u**7-315*u**8+70*u**9)


def verify_interpolator():
    tested = 0
    for q in range(1, 25):
        n = 4*q+1
        a = {k: cutoff(F(k, q)) for k in range(-2*q, 2*q+1)}
        assert all(0 <= v <= 1 for v in a.values())
        for basis in range(-q, q+1):
            # A discrete average of distinct characters on an n-cycle is zero.
            survivors = [k for k in a if (basis-k) % n == 0]
            assert survivors == [basis] and a[basis] == 1
            tested += 1
    return tested


def verify_transport():
    tested = 0
    centers = [F(-3, 2), F(-1), F(1), F(3, 2)]
    biases = [-2,-1,0,1,2]
    width = F(1, 5)
    for center, bias, j, shift in product(centers, biases, range(-4,5), [F(1,1000),F(-1,1000)]):
        m0 = F(2,5)
        m1 = m0 + shift
        r = (m0-bias)/(m1-bias)
        z = center + F(j, 100)
        assert r > 0 and abs(z*r-center) < width/2
        assert (m1-bias)*(z*r) == (m0-bias)*z
        tested += 1
    return tested


if __name__ == "__main__":
    print(verify_interpolator(), "exact cutoff and Fourier index checks")
    print(verify_transport(), "exact within-pixel transport checks")
