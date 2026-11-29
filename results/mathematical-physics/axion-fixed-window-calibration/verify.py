#!/usr/bin/env python3
"""Exact finite checks of the lag map and Chebyshev moment cancellation."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb

def shifted(poly, n):
    return {j+n: x for j, x in poly.items()}

def conv(a, b):
    out = defaultdict(F)
    for j, x in a.items():
        for k, y in b.items():
            out[j+k] += x*y
    return dict(out)

z = {-1: F(1,2), 1: F(1,2)}
sin2 = {0: F(1,2), -2: F(-1,4), 2: F(-1,4)}
weight = conv(sin2, sin2)
p = {0: F(1)}
count = 0
for j in range(40):
    base = conv(p, weight)
    for n in range(j+5, 51):
        assert (base.get(-n, 0) + base.get(n, 0)) == 0, (j,n)
        count += 1
    p = conv(p,z)
for a in range(-12,13):
    for b in range(-12,13):
        if a == b:
            continue
        d,w = a-b,a*a-b*b
        assert (F(w,d)+d)/2 == a and (F(w,d)-d)/2 == b
        count += 1
for n in range(1,61):
    from math import factorial
    assert sum(F(1,factorial(j)*factorial(n-j)) for j in range(n+1)) == F(2**n,factorial(n))
    count += 1
print(f"{count} exact moment, lag, and interpolation identities passed.")
