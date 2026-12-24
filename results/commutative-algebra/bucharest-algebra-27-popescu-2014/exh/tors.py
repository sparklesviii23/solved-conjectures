# Characteristic-free check for the base counterexample: for every F subset [8] and every
# boundary map of the integral complex C^F (Hochster-type formula), compute the invariant
# factors (Smith normal form over Z). If all nonzero invariant factors are 1, the homology of
# every C^F is free and its dimension is the same over every field, hence depth_S I/J is the
# same (= 4) over every field. Also recomputes the depth from integral ranks.
# usage: python -I tors.py
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
n = 8
G = [3, 6, 9, 12, 17, 18, 24, 33, 34, 36, 66, 129]
T = [15, 39, 71, 27, 139, 51, 45, 169, 177, 30, 86, 114]
pc = lambda x: bin(x).count('1')
inI = [any(f & s == f for f in G) for s in range(1 << n)]
inP = [inI[s] and any(s & t == s for t in T) for s in range(1 << n)]
maxfac = 1; depth = 99; nmat = 0
for F in range(1 << n):
    comp = ((1 << n) - 1) & ~F
    B = {}
    for G_ in range(1 << n):
        if G_ & comp == G_ and inP[F | G_]: B.setdefault(pc(G_), []).append(G_)
    if not B: continue
    rk = {}
    for k in sorted(B):
        if k - 1 not in B: rk[k] = 0; continue
        idx = {g: a for a, g in enumerate(B[k - 1])}
        M = [[0] * len(B[k]) for _ in B[k - 1]]
        for c, g in enumerate(B[k]):
            s = 0
            for v in range(n):
                if g >> v & 1:
                    h = g & ~(1 << v)
                    if h in idx: M[idx[h]][c] = (-1) ** s
                    s += 1
        Mx = Matrix(M)
        D = smith_normal_form(Mx, domain=ZZ)
        diag = [abs(D[a, a]) for a in range(min(D.shape)) if D[a, a] != 0]
        nmat += 1
        if diag: maxfac = max(maxfac, max(diag))
        rk[k] = len(diag)
    for k in B:
        h = len(B[k]) - rk.get(k, 0) - rk.get(k + 1, 0)
        if h > 0: depth = min(depth, pc(F) + k)   # |F| + j + 1 with j = k - 1
print(f'boundary matrices: {nmat}; largest invariant factor: {maxfac}; depth (integral ranks) = {depth}')
print('homology torsion-free for every F: depth is the same over every field' if maxfac == 1 else 'TORSION PRESENT')
