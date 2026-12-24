# r2_band.py -- Conjecture 5(ii) in the band j = n - d, 1 <= d <= D, for every n >= N0+1.
# Uses E_d(m) := e_{m-d}p(m) = sum_t gamma_t C(m, d-t) (valid for m >= 2d) and the bound
# p(n)^2 <= (1+1/n) p(n-1) p(n+1) for n >= 5001 (Lemma P3), so it suffices that
#   G_d(n) := (n-1) E_d(n)^2 - n E_{d-1}(n-1) E_{d+1}(n+1) >= 0   for all n >= N0+1.
# Certificate: all coefficients of G_d(N0+1+x) (a polynomial in x) are >= 0, and G_d(N0+1) > 0.
# Replay: python -I r2_band.py D N0
import sys
from math import comb, factorial
D = int(sys.argv[1]); N0 = int(sys.argv[2])
S = D + 2
# table e_i p(s), s <= S
c = [[0]*(S+2) for _ in range(S+1)]; c[0][0] = 1
for k in range(1, S+1):
    for n in range(k, S+1):
        a = c[n-k]; r = c[n]
        for j in range(n-k+1):
            if a[j]: r[j] += a[j]; r[j+1] += k*a[j]
def gbin(a, b):  # binomial with a >= -1 allowed
    if b < 0: return 0
    if a >= 0: return comb(a, b)
    return 1 if b == 0 else (-1)**b  # a = -1
gam = []
for t in range(S+1):
    g = 0
    for s in range(t+1):
        for i in range(s+1):
            if c[s][i]: g += c[s][i]*(-1)**(t-s)*gbin(i+t-1, t-s)
    gam.append(g)
def E(d, m):  # numeric
    return sum(gam[t]*comb(m, d-t) for t in range(d+1)) if d >= 0 else 0
# cross-check against direct table for small m
CHK = 60
cc = [[0]*(CHK+2) for _ in range(CHK+1)]; cc[0][0] = 1
for k in range(1, CHK+1):
    for n in range(k, CHK+1):
        a = cc[n-k]; r = cc[n]
        for j in range(n-k+1):
            if a[j]: r[j] += a[j]; r[j+1] += k*a[j]
for m in range(CHK+1):
    for d in range(0, m//2+1):
        assert E(d, m) == cc[m][m-d], (d, m)
print('formula E_d(m) = sum gamma_t C(m,d-t) checked for m <= %d, d <= m/2' % CHK)
# integer polynomials in x (n = N0+1+x), lists of coefficients, low degree first
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i+j] += x*y
    return r
def padd(a, b):
    r = [0]*max(len(a), len(b))
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += x
    return r
def pscale(a, s): return [s*x for x in a]
B = N0 + 1
def falling(shift, k):  # prod_{i<k} (x + B + shift - i)
    r = [1]
    for i in range(k): r = pmul(r, [B+shift-i, 1])
    return r
def Epoly(d, shift, L):  # L * E_d(B+shift+x), L divisible by d!
    r = [0]
    for t in range(d+1):
        k = d - t
        if gam[t]: r = padd(r, pscale(falling(shift, k), gam[t]*(L//factorial(k))))
    return r
bad = []
for d in range(1, D+1):
    L = factorial(d+1)
    e0 = Epoly(d-1, -1, L); e1 = Epoly(d, 0, L); e2 = Epoly(d+1, 1, L)
    G = padd(pmul([B-1, 1], pmul(e1, e1)), pscale(pmul([B, 1], pmul(e0, e2)), -1))
    while len(G) > 1 and G[-1] == 0: G.pop()
    neg = [i for i, x in enumerate(G) if x < 0]
    if neg or G[0] <= 0: bad.append((d, neg[:5]))
print('D=%d N0=%d: d with a negative coefficient (no certificate):' % (D, N0), bad if bad else 'none')
