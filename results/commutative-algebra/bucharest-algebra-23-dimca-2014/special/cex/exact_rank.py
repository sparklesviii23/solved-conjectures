# Independent exact check (no Groebner bases): dim M(f)_k = dim S_k - rank_Q span{ x^b * f_i : |b| = k-d+1 }
# computed by exact rational row reduction (python Fractions via sympy DomainMatrix over QQ).
# Usage: python exact_rank.py N D "poly in x0..xN (python syntax, ** for powers)" KMAX
import sys, itertools
import sympy as sp
from sympy.polys.matrices import DomainMatrix
n, d = int(sys.argv[1]), int(sys.argv[2])
X = sp.symbols(f'x0:{n + 1}')
f = sp.sympify(sys.argv[3], locals={f'x{i}': X[i] for i in range(n + 1)})
KMAX = int(sys.argv[4])
P = sp.Poly(f, *X)
assert P.is_homogeneous and P.total_degree() == d
grads = [sp.Poly(sp.diff(f, v), *X) for v in X]

def monos(k):
    return [e for e in itertools.product(range(k + 1), repeat=n + 1) if sum(e) == k]

def smooth(k):
    c = [1]
    for _ in range(n + 1):
        new = [0] * (len(c) + d - 2)
        for i, a in enumerate(c):
            for j in range(d - 1):
                new[i + j] += a
        c = new
    return c[k] if k < len(c) else 0

T = (n + 1) * (d - 2)
dims = []
for k in range(KMAX + 1):
    mk = monos(k)
    if k < d - 1:
        dims.append(len(mk)); continue
    idx = {e: i for i, e in enumerate(mk)}
    rows = []
    for b in monos(k - d + 1):
        for g in grads:
            row = [0] * len(mk)
            for e, c in g.terms():
                row[idx[tuple(a + bb for a, bb in zip(e, b))]] += int(c)
            rows.append(row)
    M = DomainMatrix([[sp.ZZ(v) for v in r] for r in rows], (len(rows), len(mk)), sp.ZZ).convert_to(sp.QQ)
    dims.append(len(mk) - M.rank())
sm = [smooth(k) for k in range(KMAX + 1)]
tau = dims[-1]
ct = max(q for q in range(-1, KMAX + 1) if all(dims[k] == sm[k] for k in range(q + 1)))
st = min(p for p in range(KMAX + 1) if all(dims[k] == tau for k in range(p, KMAX + 1)))
print('dim M(f)_k, k=0..%d:' % KMAX, dims)
print('dim M(f_s)_k        :', sm)
print(f'T={T} tau={tau} ct={ct} st={st} T-ct={T - ct} conjecture_holds={st >= T - ct}')
print('note: deg G <= T+1 (source Lemma 1.3), so stability is certified once KMAX >= T+2 and dims[T+1..] are equal')
