"""Formal real two-variable jets for the Hermitian matrix identity in §4.

The two formal variables s, bar-s are independent. All coefficients are exact.
"""
from fractions import Fraction
from random import Random

class Jet(dict):
    def __init__(self, value=0):
        super().__init__(value if isinstance(value, dict) else {0: Fraction(value)})
    def __add__(self, other):
        other = Jet(other)
        return Jet({i: self[i] + other[i] for i in range(4)})
    __radd__ = __add__
    def __mul__(self, other):
        c = Jet()
        for i, x in self.items():
            for j, y in Jet(other).items():
                if i & j == 0:
                    c[i | j] = c[i | j] + x*y
        return c
    __rmul__ = __mul__
    def __neg__(self):
        return (-1)*self
    def __missing__(self, key):
        return Fraction(0)
    def star(self):
        return Jet({0: self[0], 1: self[2], 2: self[1], 3: self[3]})

rng = Random(1478)
def realjet():
    u = rng.randint(-7, 7)
    return Jet({0: Fraction(rng.randint(1, 7)), 1: Fraction(u), 2: Fraction(u),
                3: Fraction(rng.randint(-7, 7))})
def logmixed(x):
    return x[3]/x[0] - x[1]*x[2]/x[0]**2
for i in range(500):
    a, b = realjet(), realjet()
    sig = Jet({k: Fraction(rng.randint(-7, 7)) for k in (1, 2, 3)})
    h = [[b+a*sig*sig.star(), -a*sig.star()], [-a*sig, a]]
    def P(j, k):
        return h[j][k][3] - sum(h[j][m][2]*h[m][k][1]/h[m][m][0] for m in (0,1))
    assert P(0,0)/b[0]+P(1,1)/a[0] == logmixed(a*b)
    assert P(1,1)/a[0] == logmixed(a)-a[0]/b[0]*sig[2]**2
    assert P(1,0)/a[0] == -sig[3]-(a[1]/a[0]-b[1]/b[0])*sig[2]
print("500 exact formal jet checks passed for all three curvature identities")
