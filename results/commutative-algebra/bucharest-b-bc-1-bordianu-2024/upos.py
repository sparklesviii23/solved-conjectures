# Is T_L/(1-t)^mu positive as a power series in u = t/(1-t)?  T_L/w^mu = sum_{N<=L} phi_N(u) (1+u)^{mu-N}
import sys
from math import comb
K = int(sys.argv[1]); LMAX = int(sys.argv[2])
def series_pow1u(e):  # (1+u)^e truncated to K
    return [comb(e, j) if e >= 0 else (-1)**j*comb(-e+j-1, j) for j in range(K+1)]
phi = [[1], [1]]
for N in range(2, LMAX+1):
    a, b = phi[-1], [0]+phi[-2]
    n = max(len(a), len(b)); phi.append([(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)])
for L in range(LMAX+1):
    mu = L//3+1
    s = [0]*(K+1)
    for N in range(L+1):
        p = series_pow1u(mu-N)
        for i, c in enumerate(phi[N]):
            for j in range(K+1-i): s[i+j] += c*p[j]
    neg = [k for k, x in enumerate(s) if x < 0]
    print(L, mu, 'neg u-coeffs', neg[:10], s[:8])
