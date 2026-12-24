"""Exact integer checks for proof_gf.md.
1. For 2 <= n <= NMAX: beta^{f(n)}_k(I_n) >= 0 for 0 <= k <= f(n), f(n) = floor((2n+1)/3),
   computed from alpha_j = C(n,j) - C(n-j+1,j) as coefficients of
   sum_j alpha_j t^j (1-t)^{q-j} (Horner in (1-t)). NMAX = 3*M0 - 2 covers every n
   with m(n) = n - f(n) < M0 = 160.
2. For 2 <= n <= 70 and all q with ceil(n/2) <= q <= n-1 and all k <= q: the identity
   beta^q_k = C(m+k-1,k) - [w^k] (1+w)^m R(w)^b,  m = n-q, b = q+1-k, R = (1-w^2)/(1-w^3),
   (for n <= 40) and, when k <= 2m+1, the single-sum form
   [w^k](1+w)^m R^b = sum_s (-1)^s C(b+s-1,s) C(m-s,k-2s).
"""
from math import comb
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 478

def f(n): return (2*n + 1)//3
def alpha(n, j):
    return comb(n, j) - (comb(n-j+1, j) if n-j+1 >= j else 0)

def betas(n, q):
    S = [alpha(n, 0)] + [0]*q
    for j in range(1, q+1):
        for i in range(q, 0, -1):      # S <- S*(1-t)
            S[i] -= S[i-1]
        S[j] += alpha(n, j)
    return S

def gam_w(m, b, k):
    # [w^k] (1+w)^m R^b via R = (1-w^2) * sum_l w^{3l}
    Rk = [1 if i % 3 == 0 else (-1 if i % 3 == 2 else 0) for i in range(k+1)]
    cur = [comb(m, i) for i in range(k+1)]
    for _ in range(b):
        new = [0]*(k+1)
        for i, v in enumerate(cur):
            if v:
                for j in range(k+1-i):
                    if Rk[j]: new[i+j] += v*Rk[j]
        cur = new
    return cur[k]

def gam_s(m, b, k):
    return sum((-1)**s*comb(b+s-1, s)*comb(m-s, k-2*s) for s in range(0, min(m, k//2)+1))

# part 2: identities
for n in range(2, 71):
    for q in range((n+1)//2, n):
        m = n - q
        bt = betas(n, q)
        for k in range(q+1):
            b = q + 1 - k
            if n <= 40:
                assert bt[k] == comb(m+k-1, k) - gam_w(m, b, k), (n, q, k)
            if k <= 2*m + 1:   # range where the single-sum form holds
                assert bt[k] == comb(m+k-1, k) - gam_s(m, b, k), (n, q, k)
print('identities verified for n <= 70')

# part 1: the conjecture for n <= NMAX
worst = None
for n in range(2, NMAX+1):
    q = f(n)
    bt = betas(n, q)
    mn = min(bt)
    assert mn >= 0, (n, bt.index(mn), mn)
print('beta^{f(n)}_k(I_n) >= 0 for all 0<=k<=f(n), 2<=n<=%d' % NMAX)
