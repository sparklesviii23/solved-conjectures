# Tools: T_L as integer polynomials in t; test membership of forms in C_e (P/(1-t)^e >= 0 coefficientwise).
import sys
from functools import lru_cache
LMAX = 90
def padd(*ps):
    n = max(len(p) for p in ps); r = [0]*n
    for p in ps:
        for i, x in enumerate(p): r[i] += x
    while len(r) > 1 and r[-1] == 0: r.pop()
    return r
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i+j] += x*y
    return r
def psc(c, a): return [c*x for x in a]
W = [1, -1]; t = [0, 1]; one = [1]
def P(*terms):  # polynomial from dict-like list of (coef, tpow, wpow)
    r = [0]
    for c, s, e in terms:
        m = [0]*s+[c]
        for _ in range(e): m = pmul(m, W)
        r = padd(r, m)
    return r
T = {-2: [0], -1: [0], 0: [1]}
for L in range(1, LMAX+1):
    T[L] = padd(one, pmul(W, T[L-1]), pmul(P((1, 1, 1)), T[L-2]))
def inC(p, e, extra=60):
    # p polynomial; check p/(1-t)^e >= 0 coefficientwise. For e<=0 multiply.
    K = len(p)+extra
    s = (p+[0]*K)[:K]
    if e >= 0:
        for _ in range(e):
            for i in range(1, K): s[i] += s[i-1]
    else:
        for _ in range(-e):
            s = [s[i]-(s[i-1] if i else 0) for i in range(K)]
    # beyond K: coefficients are polynomial in k of degree e-1 with leading coef p(1)/(e-1)!; require p(1)>=0 heuristically
    return min(s) >= 0 and (e <= 0 or sum(p) >= 0)
def mu(L): return L//3+1
