"""Independent second check check of the exact parts of proof_gf.md.

1. Lemma 1 for 2 <= n <= 80, ALL 0 <= q <= n, ALL 0 <= k <= q:
     beta^q_k (from the definition with alpha_j)
       = [w^k](1-w)^{-m} - [w^k](1+w)^{m+b}(1+w+w^2)^{-b},   m = n-q, b = q+1-k,
   with (1+w+w^2)^{-b} built from the series 1/(1+w+w^2) = (1-w)/(1-w^3)
   (a different route from gf_exact.py), and also against the u-side
   gamma = [u^k] I_n(u)(1+u)^{-b}.  Single-sum (1.1) and (1.2) checked when k <= 2m+1.
2. The finite range: beta^{f(n)}_k(I_n) >= 0 for 2 <= n <= NMAX (default 478),
   0 <= k <= f(n), by the direct alternating sum (no Horner step).
3. The Theorem of proof_gf.md itself, gamma(m,b,k) <= C(m+k-1,k) for every
   b >= 1, k >= 0, b+k <= 2m+2, for 1 <= m <= MTH (default 200): the full
   statement, not only q = f(n).
Exact Python integers throughout.
"""
from math import comb
import sys

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 478
MTH = int(sys.argv[2]) if len(sys.argv) > 2 else 200

def C(a, b):
    """Binomial with the convention C(a,b)=0 for b<0, and generalized upper index."""
    if b < 0:
        return 0
    if a >= 0:
        return comb(a, b) if b <= a else 0
    # a < 0: C(a,b) = (-1)^b C(b-a-1,b)
    return (-1)**b * comb(b - a - 1, b)

def alpha(n, j):
    return C(n, j) - C(n - j + 1, j)

def beta_def(n, q, k):
    return sum((-1)**(k - j) * C(q - j, k - j) * alpha(n, j) for j in range(k + 1))

KMAX = 81
inv = [(1 if i % 3 == 0 else (-1 if i % 3 == 1 else 0)) for i in range(KMAX + 1)]  # (1-w)/(1-w^3)
# sanity: inv * (1+w+w^2) == 1 up to degree KMAX
for d in range(KMAX + 1):
    s = inv[d] + (inv[d-1] if d >= 1 else 0) + (inv[d-2] if d >= 2 else 0)
    assert s == (1 if d == 0 else 0)
D = [[1] + [0]*KMAX]
for b in range(1, KMAX + 2):
    prev = D[-1]
    D.append([sum(prev[i] * inv[d - i] for i in range(d + 1)) for d in range(KMAX + 1)])

def gamma_w(m, b, k):
    return sum(C(m + b, k - i) * D[b][i] for i in range(k + 1))

def gamma_u(n, b, k):
    return sum(C(n + 1 - j, j) * (-1)**(k - j) * C(b + k - j - 1, k - j) for j in range(k + 1))

cnt = 0
for n in range(2, 81):
    for q in range(0, n + 1):
        m = n - q
        for k in range(q + 1):
            b = q + 1 - k
            bd = beta_def(n, q, k)
            top = C(m + k - 1, k)          # [w^k](1-w)^{-m}, = delta_{k0} when m = 0
            gu = gamma_u(n, b, k)
            gw = gamma_w(m, b, k)
            assert bd == top - gu, ('u-side', n, q, k)
            assert gu == gw, ('Lemma 1', n, q, k)
            if k <= 2*m + 1:
                T = sum((-1)**s * C(b + s - 1, s) * C(m - s, k - 2*s) for s in range(0, min(m, k//2) + 1))
                U = sum(C(m + s - 1, s) * C(m, k - 2*s) for s in range(0, k//2 + 1))
                assert T == gw, ('(1.1)', n, q, k)
                assert U == top or m == 0, ('(1.2)', n, q, k)
            cnt += 1
print('part 1: Lemma 1, u-side and (1.1)/(1.2) verified for %d triples (2<=n<=80, 0<=q<=n, 0<=k<=q)' % cnt)

def f(n): return (2*n + 1)//3
mx_m = 0
for n in range(2, NMAX + 1):
    q = f(n)
    m = n - q
    mx_m = max(mx_m, m)
    al = [alpha(n, j) for j in range(q + 1)]
    for k in range(q + 1):
        v = sum((-1)**(k - j) * comb(q - j, k - j) * al[j] for j in range(k + 1))
        assert v >= 0, (n, k, v)
print('part 2: beta^{f(n)}_k >= 0 for 2<=n<=%d, 0<=k<=f(n); max m(n) in range = %d; m(%d) = %d'
      % (NMAX, mx_m, NMAX + 1, (NMAX + 1) - f(NMAX + 1)))

# part 3: full Theorem for 1 <= m <= MTH. cur = (1+w)^m R^b truncated at degree 2m+1,
# multiply by R = (1+w)/(1+w+w^2) step by step in b.
for m in range(1, MTH + 1):
    L = 2*m + 2
    cur = [C(m, i) for i in range(L)]
    top = [C(m + k - 1, k) for k in range(L)]
    for b in range(1, 2*m + 2):
        t = [cur[i] + (cur[i-1] if i else 0) for i in range(L)]
        nw = [0]*L
        for i in range(L):
            nw[i] = t[i] - (nw[i-1] if i >= 1 else 0) - (nw[i-2] if i >= 2 else 0)
        cur = nw
        for k in range(0, 2*m + 3 - b):
            g = cur[k]
            assert g <= top[k], ('Theorem fails', m, b, k)
print('part 3: Theorem gamma(m,b,k) <= C(m+k-1,k) verified for all 1<=m<=%d, b>=1, b+k<=2m+2' % MTH)
