# Guo-Zeng (JCTA 120 (2013), Thm 1.3): G_k = sum_{n>=k} (-q;q^2)_k (-q;q^2)_{n-k} q^{2(k+1)n-k} / (q^2;q^2)_n [n-1, k-1]_{q^2}
# Check it, then test per-n positivity of R_n/(q^2;q^2)_n where Q_M = sum_n R_n/(q^2;q^2)_n.
# Replay: python3 -I gz4.py M
import sys
Mx = sys.argv[1]; sys.argv = [sys.argv[0], Mx]
exec(open('gz.py').read().split('for k in range(1, 6):')[0])
def poch_odd(t, a, b):  # t * prod_{i=a}^{b-1} (1+q^{2i+1})
    for i in range(a, b): t = times1p(t, 2*i+1)
    return t
def c(n, k):  # (-q;q^2)_k (-q;q^2)_{n-k} q^{2(k+1)n-k} [n-1,k-1]_{q^2}, NOT divided
    t = mono(2*(k+1)*n-k)
    t = poch_odd(t, 0, k); t = poch_odd(t, 0, n-k)
    return mul(t, qbinom2(n-1, k-1))
def divq2(t, n):
    for i in range(1, n+1): t = inv1m(t, 2*i)
    return t
def gz(k):
    s = [0]*(M+1); n = k
    while 2*(k+1)*n-k <= M:
        s = [x+y for x, y in zip(s, divq2(c(n, k), n))]; n += 1
    return s
for k in range(1, 6): print('GZ', k, G(k) == gz(k))
T = lambda r: r*(r+1)//2
def direct(N):
    S = [0]*(M+1)
    for r in range(1, N+1):
        e = T(r+1)
        if e <= M: S[e] += (-1)**(T(r-1) % 2)*T((r+1)//2)
    return mul(P, S)
Gs = {k: G(k) for k in range(1, 12)}
for N in [x for x in range(1, 19) if x % 4 in (1, 2)]:
    Mm = (N+1)//2
    red = [sum((-1)**(m-1)*m*Gs[m][i] for m in range(1, Mm+1)) + T(Mm)*Gs[Mm+1][i] for i in range(M+1)]
    if N % 4 == 1:
        ex = mul(P, mono(T(N+2))); red = [x+T(Mm)*y for x, y in zip(red, ex)]
    print('reduction N', N, red == direct(N))
# per-n test, M odd
for Mm in (1, 3, 5, 7):
    bad = []
    for n in range(1, 40):
        R = [0]*(M+1)
        for m in range(1, min(n, Mm)+1):
            R = [x+(-1)**(m-1)*m*y for x, y in zip(R, c(n, m))]
        if n >= Mm+1: R = [x+T(Mm)*y for x, y in zip(R, c(n, Mm+1))]
        D = divq2(R, n)
        if min(D) < 0: bad.append((n, next(i for i, x in enumerate(D) if x < 0)))
    print('M', Mm, 'per-n negative (n, first exp):', bad[:8])
