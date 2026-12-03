"""Exactly tight real cyclic family: rays C^k a, C^k a', C^k f (k = 0,1,2), C the coordinate shift,
a = (1,p,q), a' = (1,q,p), f = (1,x,x). Tight iff 2 g(a) + g(f) = 0, g(v) = (v0 v1 + v1 v2 + v2 v0)/|v|^2."""
import sys, numpy as np
from fractions import Fraction as F
from math import isqrt
from common import *
def rays(p, q, x):
    C = np.roll(np.eye(3), 1, axis=0); vs = [np.array([1, p, q], float), np.array([1, q, p], float), np.array([1, x, x], float)]
    R = np.array([np.linalg.matrix_power(C, k) @ v/np.linalg.norm(v) for v in vs for k in range(3)])
    return R + 0j
def solve_q(p, x):
    c = -(2*x + x*x)/(1 + 2*x*x)/2            # need (p+q+pq)/(1+p^2+q^2) = c
    disc = (1+p)**2 - 4*c*(c*(1+p*p) - p)
    if disc < 0 or c == 0: return None
    return ((1+p) - np.sqrt(disc))/(2*c)
def is_square(fr):
    if fr < 0: return None
    n, d = fr.numerator, fr.denominator; a, b = isqrt(n), isqrt(d)
    return F(a, b) if a*a == n and b*b == d else None
if __name__ == "__main__":
    print("float scan: x, p, q, tight residual, v(alpha=1), v(alpha=2), v(alpha=3)")
    best = (9,)
    for x in (-0.10, -0.14, -0.18, -0.22, -0.26, -0.30):
        for p in (0.02, 0.04, 0.06, 0.08, 0.10):
            q = solve_q(p, x)
            if q is None or abs(q) > 0.6: continue
            R = rays(p, q, x); res = abs(R.T @ R.conj() - 3*np.eye(3)).max()
            v = [value(R, a) for a in (1, 2, 3)]
            if v[1] < best[0]: best = (v[1], x, p, q)
            print("%.2f %.2f %.5f  %.1e  %.5f %.5f %.5f" % (x, p, q, res, *v), flush=True)
    print("lowest alpha=2 value", best)
    # exact rational members: search small denominators for a rational q
    found = []
    for xd in range(2, 13):
        for xn in range(-xd+1, 0):
            x = F(xn, xd)
            if not (F(-2, 5) < x < F(-1, 12)): continue
            c = -(2*x + x*x)/(1 + 2*x*x)/2
            for pd in range(2, 41):
                for pn in range(1, pd):
                    p = F(pn, pd)
                    if p > F(1, 6): continue
                    s = is_square((1+p)**2 - 4*c*(c*(1+p*p) - p))
                    if s is None: continue
                    q = ((1+p) - s)/(2*c)
                    if q != p and abs(q) < F(1, 2): found.append((x, p, q))
    print("exact rational solutions:", len(found))
    for x, p, q in found[:40]:
        R = rays(float(p), float(q), float(x)); print(" x=%s p=%s q=%s  v2=%.5f v1=%.5f" % (x, p, q, value(R, 2), value(R, 1)), flush=True)
