# Z/2- and Z/3-graded extensions R of a fixed commutative fusion ring R_0, built from
#   (1) a based R_0-module R_1 (nonnegative integer matrices M_y) and
#   (2) for Z/2: an involution on R_1 (products R_1 x R_1 -> R_0 are then forced: N_{x x'}^y = (M_y)_{x, x'*});
#       for Z/3: R_2 = R_1^*, products R_1 x R_1 -> R_2 given by a symmetric tensor T (searched).
# Every candidate is checked with check_ring (all axioms incl. associativity); nilpotency and dual numbers reported.
# usage: python r2_design.py R0NAME "d1,d2,..." 2|3
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from math import sqrt
from r2_lib import check_ring, adjoint_series, krein
from r2_ext import build as _build
import json

def build(name):
    if name.startswith('file:'):
        _, path, idx = name.split(':')
        rec = [json.loads(l) for l in open(path)][int(idx)]
        return rec['N'], rec['dual'], rec['d']
    return _build(name)

def canon_key(N, d):
    # invariant used to drop duplicates: sorted multiset of (dim, sorted fusion-matrix eigenvalue moduli)
    n = len(N)
    L = [np.array([[N[i][j][k] for j in range(n)] for k in range(n)], dtype=float) for i in range(n)]
    sig = sorted((round(d[i], 6), tuple(sorted(np.round(np.abs(np.linalg.eigvals(L[i])), 5)))) for i in range(n))
    tr = sorted(round(float(np.trace(L[i] @ L[j] @ L[k])), 3) for i in range(n) for j in range(i, n) for k in range(j, n))
    return str((sig, tr))

def modules(N0, dual0, d0, dX):
    r0 = len(N0); m = len(dX)
    order = list(range(1, r0))
    order.sort(key=lambda y: (abs(d0[y] - 1) > 1e-9, y))
    M = {0: np.eye(m, dtype=int)}
    out = []
    def cols(y, x, fixedcol):
        # nonneg integer vectors c (indexed by x') with sum c_x' dX_x' = d0[y] dX[x], respecting fixed entries
        res = []
        def rec(k, rem, v):
            if k == m:
                if abs(rem) < 1e-9: res.append(tuple(v))
                return
            if fixedcol[k] is not None:
                if fixedcol[k] * dX[k] <= rem + 1e-9: v.append(fixedcol[k]); rec(k + 1, rem - fixedcol[k] * dX[k], v); v.pop()
                return
            for c in range(int(rem / dX[k] + 1e-9) + 1):
                v.append(c); rec(k + 1, rem - c * dX[k], v); v.pop()
        rec(0, d0[y] * dX[x], [])
        return res
    def rec_y(t):
        if t == len(order):
            # full relations
            for a in range(r0):
                for b in range(r0):
                    lhs = M[a] @ M[b]
                    rhs = sum(N0[a][b][w] * M[w] for w in range(r0))
                    if not np.array_equal(lhs, rhs): return
            out.append({k: v.copy() for k, v in M.items()})
            return
        y = order[t]
        if y in M: rec_y(t + 1); return
        ys = dual0[y]
        A = np.full((m, m), -1, dtype=int)
        def rec_x(x):
            if x == m:
                My = A.copy(); M[y] = My; M[ys] = My.T.copy()
                ok = all(np.array_equal(My @ M[z], M[z] @ My) for z in list(M))
                if ok and ys == y: ok = np.array_equal(My, My.T)
                if ok: rec_y(t + 1)
                del M[y]
                if ys in M: del M[ys]
                return
            fixed = [None if A[k][x] < 0 else int(A[k][x]) for k in range(m)]
            for c in cols(y, x, fixed):
                saved = A.copy(); good = True
                for k in range(m):
                    A[k][x] = c[k]
                    if ys == y:
                        if A[x][k] >= 0 and A[x][k] != c[k] and k != x: good = False
                        A[x][k] = c[k] if A[x][k] < 0 else A[x][k]
                if good: rec_x(x + 1)
                A[:] = saved
        rec_x(0)
    rec_y(0)
    return out

def spectrum_mult(N0, Ms, r0):
    # multiplicities of characters of R_0 in the module (via a generic element)
    rng = np.random.default_rng(3)
    c = rng.normal(size=r0)
    Mg = sum(c[y] * Ms[y] for y in range(r0))
    w = np.linalg.eigvals(Mg)
    w = np.round(w, 6)
    vals, counts = np.unique(np.round(w.real, 5) + 1j * np.round(w.imag, 5), return_counts=True)
    return max(counts)

def assemble_z2(N0, dual0, d0, Ms, inv):
    r0 = len(N0); m = len(inv); n = r0 + m
    N = [[[0] * n for _ in range(n)] for _ in range(n)]
    for a in range(r0):
        for b in range(r0):
            for c in range(r0): N[a][b][c] = N0[a][b][c]
        for x in range(m):
            for x2 in range(m):
                N[a][r0 + x][r0 + x2] = N[r0 + x][a][r0 + x2] = int(Ms[a][x2][x])
    for x in range(m):
        for x2 in range(m):
            for y in range(r0):
                N[r0 + x][r0 + x2][y] = int(Ms[y][x][inv[x2]])
    return N, list(dual0) + [r0 + inv[x] for x in range(m)]

def assemble_z3(N0, dual0, d0, Ms, T, m):
    r0 = len(N0); n = r0 + 2 * m
    X = lambda i: r0 + i; Xs = lambda i: r0 + m + i
    N = [[[0] * n for _ in range(n)] for _ in range(n)]
    for a in range(r0):
        for b in range(r0):
            for c in range(r0): N[a][b][c] = N0[a][b][c]
        for x in range(m):
            for x2 in range(m):
                N[a][X(x)][X(x2)] = N[X(x)][a][X(x2)] = int(Ms[a][x2][x])
                N[a][Xs(x)][Xs(x2)] = N[Xs(x)][a][Xs(x2)] = int(Ms[dual0[a]][x2][x])
    for x in range(m):
        for x2 in range(m):
            for y in range(r0):
                N[X(x)][Xs(x2)][y] = N[Xs(x2)][X(x)][y] = int(Ms[y][x][x2])
            for x3 in range(m):
                N[X(x)][X(x2)][Xs(x3)] = T[tuple(sorted((x, x2, x3)))]
                N[Xs(x)][Xs(x2)][X(x3)] = T[tuple(sorted((x, x2, x3)))]
    return N, list(dual0) + [Xs(i) for i in range(m)] + [X(i) for i in range(m)]

def tensors(m, dX, Ms, r0):
    trip = sorted({tuple(sorted(t)) for t in itertools.product(range(m), repeat=3)})
    out = []
    T = {}
    def ok_partial():
        for x in range(m):
            for x2 in range(x, m):
                vals = [T.get(tuple(sorted((x, x2, z)))) for z in range(m)]
                if None in vals:
                    s = sum(v * dX[z] for z, v in enumerate(vals) if v is not None)
                    if s > dX[x] * dX[x2] + 1e-9: return False
                else:
                    if abs(sum(v * dX[z] for z, v in enumerate(vals)) - dX[x] * dX[x2]) > 1e-9: return False
        return True
    def rec(i):
        if i == len(trip):
            # equivariance: sum_z T(x,x',z) M_y[x''... ] check: sum_{x''} T(x,x',x'') M_y[x'',z] == sum_w M_y[w,x] T(w,x',z)
            Tf = np.zeros((m, m, m), dtype=int)
            for a, b, c in itertools.product(range(m), repeat=3): Tf[a, b, c] = T[tuple(sorted((a, b, c)))]
            for y in range(r0):
                My = Ms[y]
                lhs = np.einsum('abk,kz->abz', Tf, My)
                rhs = np.einsum('wa,wbz->abz', My, Tf)
                if not np.array_equal(lhs, rhs): return
            out.append(dict(T)); return
        t = trip[i]
        bound = int(min(dX[t[0]] * dX[t[1]] / dX[t[2]], dX[t[0]] * dX[t[2]] / dX[t[1]], dX[t[1]] * dX[t[2]] / dX[t[0]]) + 1e-9)
        for v in range(bound + 1):
            T[t] = v
            if ok_partial(): rec(i + 1)
            del T[t]
    rec(0)
    return out

def report(N, dual, tag):
    r = check_ring(N, dual)
    if r != 'ok': return None
    ser, nil = adjoint_series(N, dual)
    P = krein(N)[0]
    mn = P.real.min(); mi = abs(P.imag).max()
    flag = 'NON-RN' if (mn < -1e-9 or mi > 1e-9) else 'RN'
    return nil, flag, mn, [len(s) for s in ser]

if __name__ == '__main__':
    N0, dual0, d0 = build(sys.argv[1])
    dX = [eval(x, {'sqrt': sqrt}) for x in sys.argv[2].split(',')]
    g = int(sys.argv[3]); r0 = len(N0); m = len(dX)
    mods = modules(N0, dual0, d0, dX)
    print('modules', len(mods), flush=True)
    res = {}
    outf = open(sys.argv[4], 'a') if len(sys.argv) > 4 else None
    seenk = set()
    def save(N, dual):
        if outf is None: return
        dd = list(map(float, krein(N)[2]))
        k = canon_key(N, dd)
        if k in seenk: return
        seenk.add(k)
        outf.write(json.dumps({'N': N, 'dual': dual, 'd': dd, 'src': sys.argv[1:4]}) + '\n'); outf.flush()
    for Ms in mods:
        mult = spectrum_mult(N0, Ms, r0)
        if mult > 1: continue
        if g == 2:
            for inv in itertools.permutations(range(m)):
                if any(inv[inv[i]] != i or abs(dX[inv[i]] - dX[i]) > 1e-9 for i in range(m)): continue
                N, dual = assemble_z2(N0, dual0, d0, Ms, inv)
                rep = report(N, dual, '')
                if rep: res[rep[:2]] = res.get(rep[:2], 0) + 1; save(N, dual)
                if rep and rep[1] == 'NON-RN': print('FOUND', rep, N, flush=True)
        else:
            for T in tensors(m, dX, Ms, r0):
                N, dual = assemble_z3(N0, dual0, d0, Ms, T, m)
                rep = report(N, dual, '')
                if rep: res[rep[:2]] = res.get(rep[:2], 0) + 1; save(N, dual)
                if rep and rep[1] == 'NON-RN': print('FOUND', rep, N, flush=True)
    print('results (nilpotent, RN?) -> count of labelled rings:', res)
