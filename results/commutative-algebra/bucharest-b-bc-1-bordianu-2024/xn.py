# X_n = (1-t)^{f(n)} H_{I_n}(t), f(n) = floor((2n+1)/3); H via recursion H_n = H_{n-1} + t/(1-t) H_{n-2} + t^2/(1-t)^n.
# Look for an invariant: X_n - c * t^2/(1-t)^{n-f(n)} >= 0 ?
import sys
from fractions import Fraction
K = int(sys.argv[1]); NMAX = int(sys.argv[2])
def series_inv1m_pow(e, shift=0, c=1):  # c t^shift/(1-t)^e, e may be <=0
    from math import comb
    s = [0]*(K+1)
    for i in range(K+1-shift):
        s[i+shift] = c*(comb(e+i-1, i) if e > 0 else ((-1)**i*comb(-e, i) if i <= -e else 0)) if e != 0 else (c if i == 0 else 0)
    return s
def mul1m(s, e):  # s*(1-t)^e, e integer (neg -> divide)
    s = s[:]
    if e >= 0:
        for _ in range(e):
            s = [s[i]-(s[i-1] if i else 0) for i in range(K+1)]
    else:
        for _ in range(-e):
            for i in range(1, K+1): s[i] += s[i-1]
    return s
def add(*a): return [sum(x) for x in zip(*a)]
H = {0: [0]*(K+1), 1: [0]*(K+1)}
for n in range(2, NMAX+1):
    H[n] = add(H[n-1], [0]+mul1m(H[n-2], -1)[:K], series_inv1m_pow(n, 2))
f = lambda n: (2*n+1)//3
for n in range(2, NMAX+1):
    X = mul1m(H[n], f(n))
    m = n-f(n)
    P = series_inv1m_pow(m, 2)
    best = min((Fraction(X[i], P[i]) for i in range(K+1) if P[i]), default=None)
    print(n, n % 3, 'minX', min(X), ' min X/(t^2/(1-t)^m) =', float(best), ' X[:8]', X[:8])
