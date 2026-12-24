"""Sanity checks (not needed for the proof): for 1 <= m <= MM and all b >= 1, k >= 0 with
b+k <= 2m+1:  gamma(m,b,k) - gamma(m-2,b,k-2) <= C(m+k-1,k)  (the cycle Theorem), and the
Regime II monotonicity of T^J_s for 2 <= k <= sqrt(m)."""
from math import comb, isqrt
import sys
from cyc_exact import gbinom
MM = int(sys.argv[1]) if len(sys.argv) > 1 else 100
def table(M, N):
    # rows[b][i] = [w^i](1+w)^M R^b for b = 0..N, i <= N
    R = [1 if i % 3 == 0 else (-1 if i % 3 == 2 else 0) for i in range(N+1)]
    cur = [gbinom(M, i) for i in range(N+1)]; rows = [cur]
    for _ in range(N):
        # multiply by (1-w^2) then by 1/(1-w^3)
        a = [cur[i] - (cur[i-2] if i >= 2 else 0) for i in range(N+1)]
        for i in range(3, N+1): a[i] += a[i-3]
        cur = a; rows.append(cur)
    return rows
bad = 0
for m in range(1, MM+1):
    N = 2*m+1
    A = table(m, N); Bm = table(m-2, N)
    for b in range(1, N+1):
        for k in range(0, N+1-b):
            g = A[b][k] - (Bm[b][k-2] if k >= 2 else 0)
            if g > comb(m+k-1, k): bad += 1
print('cycle theorem violations for m <=', MM, ':', bad)
bad2 = 0
for m in range(4, 300):
    for k in range(2, isqrt(m)+1):
        for b in range(1, 2*m+2-k):
            T = [comb(b+s-1, s)*(comb(m-s, k-2*s) - gbinom(m-2-s, k-2-2*s)) for s in range(1, k//2+1)]
            if any(T[i+1] > T[i] for i in range(len(T)-1)) or min(T) < 0: bad2 += 1
print('Regime II violations (m<300):', bad2)
