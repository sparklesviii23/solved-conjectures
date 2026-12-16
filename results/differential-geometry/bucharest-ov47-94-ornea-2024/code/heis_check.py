# Sanity check (not part of the proof): on the Lie algebra h_{2k+1} + R
# (Lie algebra of the Heisenberg-type Vaisman nilmanifold of complex dim k+1),
# every closed invariant 2-form w has w^{k+1} = 0 for k >= 2, while for k = 1
# (Kodaira-Thurston) some closed w has w^2 != 0.
# Pure Python, exact rational arithmetic. Run: python3 -I heis_check.py
import itertools, random
from fractions import Fraction as F

def run(k, trials=5):
    N = 2*k + 2                      # basis e0..e_{N-1}; e_{2k} = eta, e_{2k+1} = dt
    eta, dt = 2*k, 2*k + 1
    # d on 1-forms: d e_eta = sum e_{2i} ^ e_{2i+1}, others closed
    pairs = list(itertools.combinations(range(N), 2))
    triples = list(itertools.combinations(range(N), 3))
    tidx = {t: i for i, t in enumerate(triples)}
    def wedge_sign(lst):
        # sign of sorting permutation, 0 if repeated
        if len(set(lst)) < len(lst): return 0, None
        s = 1; l = list(lst)
        for i in range(len(l)):
            for j in range(len(l) - 1 - i):
                if l[j] > l[j+1]: l[j], l[j+1] = l[j+1], l[j]; s = -s
        return s, tuple(l)
    def d1(a):  # returns dict pair->coef
        if a == eta: return {(2*i, 2*i+1): 1 for i in range(k)}
        return {}
    # d(e_a ^ e_b) = d e_a ^ e_b - e_a ^ d e_b
    cols = []
    for (a, b) in pairs:
        v = [F(0)] * len(triples)
        for (p, q), c in d1(a).items():
            s, t = wedge_sign([p, q, b])
            if s: v[tidx[t]] += c * s
        for (p, q), c in d1(b).items():
            s, t = wedge_sign([a, p, q])
            if s: v[tidx[t]] -= c * s
        cols.append(v)
    # kernel of matrix (triples x pairs)
    m, n = len(triples), len(pairs)
    M = [[cols[j][i] for j in range(n)] for i in range(m)]
    piv = []; r = 0
    for c in range(n):
        pr = next((i for i in range(r, m) if M[i][c] != 0), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]
        inv = 1 / M[r][c]; M[r] = [x * inv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [F(0)] * n; v[fc] = F(1)
        for i, pc in enumerate(piv): v[pc] = -M[i][fc]
        basis.append(v)
    # pfaffian of skew matrix A (2n x 2n) via w^n / n! = Pf(A) e_0...e_{N-1}
    def pf(A):
        n2 = len(A)
        if n2 == 0: return F(1)
        tot = F(0)
        for j in range(1, n2):
            if A[0][j] == 0: continue
            rest = [i for i in range(1, n2) if i != j]
            sub = [[A[x][y] for y in rest] for x in rest]
            tot += (-1) ** (j + 1) * A[0][j] * pf(sub)
        return tot
    res = []
    for _ in range(trials):
        coef = [F(random.randint(-9, 9)) for _ in basis]
        w = [sum(c * b[j] for c, b in zip(coef, basis)) for j in range(n)]
        A = [[F(0)] * N for _ in range(N)]
        for (a, b), c in zip(pairs, w): A[a][b] = c; A[b][a] = -c
        res.append(pf(A))
    return len(basis), res

random.seed(1)
for k in (1, 2, 3):
    dimZ, pfs = run(k)
    print(f"h_{2*k+1}+R (complex dim {k+1}): dim closed 2-forms = {dimZ}; Pf(w) on random closed w = {[str(x) for x in pfs]}")
