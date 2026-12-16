# Check a candidate closed form for the truncation error of Gauss's identity (Guo-Zeng type):
#   G_k := (-1)^(k-1) * ( P * sum_{j=0}^{k-1} (-1)^j q^{j(2j+1)} (1-q^{2j+1}) - 1 ),  P = (-q;q^2)_inf/(q^2;q^2)_inf
#   candidate: G_k = sum_{n>=k} (-q;q^2)_n q^{2(k+1)n-k} / (q^2;q^2)_n * [n-1 choose k-1]_{q^2}
# Replay: python3 -I gz.py M
import sys
M = int(sys.argv[1])
def mul(a, b):
    c = [0]*(M+1)
    for i, x in enumerate(a):
        if x:
            for j in range(M+1-i):
                if b[j]: c[i+j] += x*b[j]
    return c
def one(): c = [0]*(M+1); c[0] = 1; return c
def mono(e, c=1):
    r = [0]*(M+1)
    if e <= M: r[e] = c
    return r
def inv1m(a, e):  # a / (1-q^e)
    a = a[:]
    for n in range(e, M+1): a[n] += a[n-e]
    return a
def times1p(a, e, s=1):  # a*(1+s q^e)
    r = a[:]
    for n in range(M, e-1, -1): r[n] += s*a[n-e]
    return r
P = one()
for o in range(1, M+1, 2): P = times1p(P, o)
for e in range(2, M+1, 2): P = inv1m(P, e)
def G(k):
    s = [0]*(M+1)
    for j in range(k):
        t = times1p(mono(j*(2*j+1), (-1)**j), 2*j+1, -1)
        s = [x+y for x, y in zip(s, t)]
    e = mul(P, s); e[0] -= 1
    return [(-1)**(k-1)*x for x in e]
def qbinom2(n, k):  # [n choose k]_{q^2} as list
    if k < 0 or k > n: return [0]*(M+1)
    r = one()
    for i in range(k):  # prod (1-q^{2(n-i)})/(1-q^{2(i+1)})
        r = times1p(r, 2*(n-i), -1)
    for i in range(k):
        r = inv1m(r, 2*(i+1))
    return r
def cand(k):
    s = [0]*(M+1); n = k
    while 2*(k+1)*n-k <= M:
        t = mono(2*(k+1)*n-k)
        for i in range(n): t = times1p(t, 2*i+1)
        for i in range(1, n+1): t = inv1m(t, 2*i)
        t = mul(t, qbinom2(n-1, k-1))
        s = [x+y for x, y in zip(s, t)]; n += 1
    return s
for k in range(1, 6):
    g = G(k); c = cand(k)
    print(k, 'match' if g == c else 'MISMATCH', 'min', min(g), 'first nonzero', next((i for i, x in enumerate(g) if x), None))
if len(sys.argv) > 2:
    for k in (1, 2):
        print('G', k, G(k)[:40]); print('C', k, cand(k)[:40])
