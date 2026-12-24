# Round 2. Exact Hessian ranks (second fundamental form) for G(3,6), G(2,7) and IG(2,7) = G(2,7) cap H.
# X = GL_N-orbit of v = e_0^...^e_{r-1} in P(Lambda^r C^N). For h in (gl_N . v)^perp, the Hessian of h at v is
# M_ab = h(E_a E_b v) (symmetric; its kernel contains the stabiliser), and rank M = rank II_v(h).
# For a hyperplane section Y = X cap {w0 = 0} through v, restrict M to g_Y = {A : w0(A v) = 0}.
# If [h] in X* is general, the dual defect is k = n - rank. An exact rank r at one rational (x,h) gives
# r <= generic rank, i.e. k <= n - r; r = n is an exact certificate that X is not dual defective.
# Run: python -I r2_hessian.py
import random
from fractions import Fraction as Fr
from itertools import combinations

def act(a, b, vec):  # E_ab acting on a vector of Lambda^r (dict sorted-tuple -> coeff)
    out = {}
    for t, c in vec.items():
        if b not in t: continue
        l = list(t); l[l.index(b)] = a
        if len(set(l)) < len(l): continue
        sign = 1  # sort with sign
        for i in range(len(l)):
            for j in range(len(l) - 1 - i):
                if l[j] > l[j + 1]: l[j], l[j + 1] = l[j + 1], l[j]; sign = -sign
        k = tuple(l); out[k] = out.get(k, 0) + sign * c
    return {k: c for k, c in out.items() if c}

def rank(rows):
    M = [[Fr(x) for x in r] for r in rows]
    if not M: return 0
    rk = 0; ncol = len(M[0])
    for col in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col] / M[rk][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def kernel(rows, ncol):  # exact basis of {x : rows x = 0}
    M = [[Fr(x) for x in r] for r in rows]; piv_cols = []; rk = 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        M[rk] = [x / M[rk][col] for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        piv_cols.append(col); rk += 1
    free = [c for c in range(ncol) if c not in piv_cols]; basis = []
    for fc in free:
        x = [Fr(0)] * ncol; x[fc] = Fr(1)
        for i, pc in enumerate(piv_cols): x[pc] = -M[i][fc]
        basis.append(x)
    return basis

def study(N, r, section=False, seed=1):
    rng = random.Random(seed)
    v = {tuple(range(r)): 1}
    gens = [(a, b) for a in range(N) for b in range(N)]
    basisV = list(combinations(range(N), r))
    Av = [act(a, b, v) for a, b in gens]
    tang = set(k for d in Av for k in d)          # support of g.v (coordinate subspace here)
    hsup = [t for t in basisV if t not in tang]
    h = {t: rng.randint(-9, 9) for t in hsup}
    def hval(d): return sum(h.get(k, 0) * c for k, c in d.items())
    M = [[hval(act(a1, b1, Av[j])) for j in range(len(gens))] for (a1, b1) in gens]
    assert all(M[i][j] == M[j][i] for i in range(len(gens)) for j in range(len(gens))), "not symmetric"
    n = rank([[d.get(t, 0) for t in basisV] for d in Av]) - 1
    if not section:
        return n, rank(M)
    # hyperplane section by a random skew form w0 (r = 2) with w0(v) = 0
    w0 = {t: (rng.randint(-9, 9) if t != tuple(range(r)) else 0) for t in basisV}
    S = [[0] * N for _ in range(N)]
    for (i, j), c in w0.items(): S[i][j] = c; S[j][i] = -c
    rk_w0 = rank(S)
    cond = [[sum(w0[k] * c for k, c in d.items()) for d in Av]]  # w0(A v) = 0, one linear condition on A
    G = kernel(cond, len(gens))
    MY = [[sum(g1[a] * M[a][b] * g2[b] for a in range(len(gens)) if g1[a] for b in range(len(gens)) if g2[b])
           for g2 in G] for g1 in G]
    TY = [[sum(g[a] * Av[a].get(t, 0) for a in range(len(gens))) for t in basisV] for g in G]
    nY = rank(TY) - 1
    return n, rank(M), rk_w0, nY, rank(MY)

for seed in (1, 2, 3):
    n, r = study(6, 3, seed=seed)
    print(f"G(3,6)  seed {seed}: n={n} Hessian rank={r} -> k={n-r} (exact certificate: not DD)" if r == n else
          f"G(3,6)  seed {seed}: n={n} rank={r} -> k<={n-r}")
for seed in (1, 2, 3):
    n, r = study(7, 2, seed=seed)
    print(f"G(2,7)  seed {seed}: n={n} Hessian rank={r} -> k<={n-r}")
for seed in (1, 2, 3):
    n, r, rw, nY, rY = study(7, 2, section=True, seed=seed)
    print(f"IG(2,7) seed {seed}: rank w0={rw} n_Y={nY} Hessian rank={rY} -> k<={nY-rY}")
