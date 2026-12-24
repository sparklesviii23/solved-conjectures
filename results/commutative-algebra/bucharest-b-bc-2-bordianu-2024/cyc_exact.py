"""Exact integer checks for proof.md (cycle C_n, Conjecture 3.16(3)).
1. Identity, for 3 <= n <= 45, every q with ceil(n/2) <= q <= n-1, every k <= q:
     beta^q_k(J_n) = C(m+k-1,k) - gamma(m,b,k) + gamma(m-2,b,k-2),
   m = n-q, b = q+1-k, gamma(M,b,k) = [w^k](1+w)^M R(w)^b, R = (1-w^2)/(1-w^3)
   ((1+w)^M is the binomial series when M < 0).
2. For 3 <= n <= NMAX (default 477 = largest n with ceil(n/3) <= 159):
     beta^{q}_k(J_n) >= 0 for 0 <= k <= q = floor(2n/3).
alpha_j(J_n) = C(n,j) - (n/(n-j)) C(n-j,j) for j < n (only j <= q < n is used).
"""
from math import comb
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 477

def gbinom(N, i):
    if i < 0: return 0
    if N >= 0: return comb(N, i)
    return (-1)**i*comb(i-N-1, i)

def alphaJ(n, j):
    if j == 0: return 0
    ind = n*comb(n-j, j)//(n-j)       # independent j-sets of C_n, j < n
    return comb(n, j) - ind

def betas(alpha, n, q):
    S = [alpha(n, 0)] + [0]*q
    for j in range(1, q+1):
        for i in range(q, 0, -1):
            S[i] -= S[i-1]
        S[j] += alpha(n, j)
    return S

def gamma(M, b, k):
    if k < 0: return 0
    Rk = [1 if i % 3 == 0 else (-1 if i % 3 == 2 else 0) for i in range(k+1)]
    cur = [gbinom(M, i) for i in range(k+1)]
    for _ in range(b):
        new = [0]*(k+1)
        for i, v in enumerate(cur):
            if v:
                for j in range(k+1-i):
                    if Rk[j]: new[i+j] += v*Rk[j]
        cur = new
    return cur[k]

if __name__ == '__main__':
    for n in range(3, 46):
        for q in range((n+1)//2, n):
            m = n - q
            bt = betas(alphaJ, n, q)
            for k in range(q+1):
                b = q + 1 - k
                assert bt[k] == comb(m+k-1, k) - gamma(m, b, k) + gamma(m-2, b, k-2), (n, q, k)
    print('cycle identity verified for 3 <= n <= 45')
    for n in range(3, NMAX+1):
        q = (2*n)//3
        bt = betas(alphaJ, n, q)
        assert min(bt) >= 0, (n, bt)
    print('beta^{floor(2n/3)}_k(J_n) >= 0 for all k, 3 <= n <= %d' % NMAX)
