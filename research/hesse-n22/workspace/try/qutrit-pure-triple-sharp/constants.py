"""Exact rational endpoint checks for the three-ray proof. No dependencies."""
from fractions import Fraction as Q
from math import isqrt

def root(x):
    assert x >= 0
    S = 10**12
    y = Q(isqrt((x * S**2).__floor__()), S)
    assert y*y <= x < (y + Q(1,S))**2
    return y

def up(x):
    return root(x) + Q(1,10**12)

def check(m, value):
    u = Q(value, 10000)
    K = 9*u*u/4
    h = Q(1,2)
    assert K < 2 and 2*(1-u*u)+K > 2
    # cap y = sqrt(det Gram) by Gram arithmetic-geometric mean
    lo, hi = Q(0), Q(1)
    w = root(12*(1-u))
    for _ in range(50):
        y = (lo+hi)/2
        d = K-w*y
        if d <= 0 or y*y >= d-2+2*(1-d/3)*up(1-d/3):
            hi = y
        else:
            lo = y
    d = K-w*hi
    assert 0 < d < 2 and hi*hi > d-2+2*(1-d/3)*up(1-d/3)
    k = w/hi
    # Three sparse selection. Certify the weight split with an optimized l.
    t2 = 1-u*u/2
    def t3(l):
        L = (root(h)+root(h-l)+root(l))**2/3
        r = (l/(1-l))**2
        return min((t2-r)/(1-r), 1-h*(1-(1-u)*L)**2)
    l = max((Q(i,1000) for i in range(50,201)),key=t3)
    T = t3(l)
    assert 0 < l < Q(1,4) and h < T < t2
    B = h-root((T-h)/2)
    H = h-root((2-K)/8)
    assert Q(1,4) < B < H < h
    assert h+2*(h-B)**2 <= T
    assert h+2*(h-H)**2 <= h+(2-K)/4
    # Lower bounds for the distinct average
    def gap(b,f):
        D = b*((h-b)**2+f/2)
        return 3*(h+f)*m/(m-1)+6*k*D*m*m/((m-1)*(m-2))-K
    f = (h-H)*(1-2*B+3*B*(h-H)/2)/(1-B)
    g1, g2 = gap(B,Q(0)), gap(H,f)
    assert min(g1,g2) > 0, (m,value,float(g1),float(g2))
    V = Q(79313,100000)
    mixed = (u-V)/(1+2*u)
    print("m=%d U=%s l=%s B=%.9f H=%.9f k=%.9f margins=(%.9f, %.9f) mixed=%s" %
          (m,u,l,float(B),float(H),float(k),float(g1),float(g2),mixed))

if __name__ == "__main__":
    assert __debug__
    for row in [(5,9416),(6,9379),(7,9298),(8,9238)]:
        check(*row)
