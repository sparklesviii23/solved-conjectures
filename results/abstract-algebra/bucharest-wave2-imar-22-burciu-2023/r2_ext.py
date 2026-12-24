# Z/m-graded extensions of a fixed nilpotent commutative fusion ring R_0 (trivial component).
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
# usage: python r2_ext.py R0NAME "dims of R_1|dims of R_2|..."   (components in order of Z/m)
# R0NAME: Z<n> (cyclic group ring), TY<n> (Tambara-Yamagami ring of Z/n), TY22 (of Z2xZ2), ISxIS (Ising x Ising),
#         products with 'x', e.g. TY2xZ2.
import sys, itertools, numpy as np
from math import sqrt
import r2_search as S
from r2_lib import adjoint_series, krein, check_ring

def group_ring(G):  # G list of cyclic orders
    el = list(itertools.product(*[range(k) for k in G]))
    idx = {e: i for i, e in enumerate(el)}; n = len(el)
    N = [[[0] * n for _ in range(n)] for _ in range(n)]
    for a in el:
        for b in el:
            N[idx[a]][idx[b]][idx[tuple((x + y) % k for x, y, k in zip(a, b, G))]] = 1
    dual = [idx[tuple((-x) % k for x, k in zip(a, G))] for a in el]
    return N, dual, [1.0] * n

def TY(G):
    N0, dual0, _ = group_ring(G); a = len(N0); n = a + 1
    N = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(a):
        for j in range(a):
            for k in range(a): N[i][j][k] = N0[i][j][k]
        N[i][a][a] = N[a][i][a] = 1
        N[a][a][i] = 1
    return N, dual0 + [a], [1.0] * a + [sqrt(a)]

def heis(p):
    # ring of Rep(Heisenberg group of order p^3): K=Z_p^2 plus X_1..X_{p-1} of dim p
    N0, dual0, _ = group_ring([p, p]); a = len(N0); n = a + p - 1
    N = [[[0] * n for _ in range(n)] for _ in range(n)]
    X = lambda j: a + j - 1
    for i in range(a):
        for j in range(a):
            for k in range(a): N[i][j][k] = N0[i][j][k]
        for j in range(1, p): N[i][X(j)][X(j)] = N[X(j)][i][X(j)] = 1
    for i in range(1, p):
        for j in range(1, p):
            if (i + j) % p == 0:
                for k in range(a): N[X(i)][X(j)][k] = 1
            else: N[X(i)][X(j)][X((i + j) % p)] = p
    return N, dual0 + [X((-j) % p) for j in range(1, p)], [1.0] * a + [float(p)] * (p - 1)

def tensor(R1, R2):
    N1, u1, d1 = R1; N2, u2, d2 = R2; n1, n2 = len(N1), len(N2); n = n1 * n2
    N = [[[N1[i // n2][j // n2][k // n2] * N2[i % n2][j % n2][k % n2] for k in range(n)] for j in range(n)] for i in range(n)]
    return N, [u1[i // n2] * n2 + u2[i % n2] for i in range(n)], [d1[i // n2] * d2[i % n2] for i in range(n)]

def generic(typ, idx):
    d = [float(x) for x in typ.split(',')]
    S.MOD = 1; S.DEG = [0] * len(d)
    seen = []
    for dual in S.involutions(d):
        for N in S.search(d, dual, 10**9, [0] * len(d), 1):
            c = S.canon(N, d)
            if c not in [q[0] for q in seen]: seen.append((c, N, list(dual)))
    _, N, dual = seen[idx]
    return N, dual, list(d)

def build(name):
    if name.startswith('gen:'):
        _, typ, idx = name.split(':'); return generic(typ, int(idx))
    R = None
    for part in name.split('x'):
        if part.startswith('Z'): P = group_ring([int(c) for c in part[1:].split('.')])
        elif part == 'TY22': P = TY([2, 2])
        elif part.startswith('HEIS'): P = heis(int(part[4:]))
        elif part.startswith('TY'): P = TY([int(part[2:])])
        elif part == 'IS': P = TY([2])
        R = P if R is None else tensor(R, P)
    return R

if __name__ == '__main__':
    N0, dual0, d0 = build(sys.argv[1])
    assert check_ring(N0, dual0) == 'ok'
    comps = sys.argv[2].split('|'); MOD = len(comps) + 1
    d = list(d0); deg = [0] * len(d0)
    for g, c in enumerate(comps):
        for x in c.split(','):
            d.append(eval(x, {'sqrt': sqrt})); deg.append(g + 1)
    S.MOD = MOD; S.DEG = deg
    n = len(d); m0 = len(d0)
    # involutions on R_0 fixed, on the rest enumerate
    seen = {}; verbose = len(sys.argv) > 3
    def invs():
        def rec(i, cur):
            if i == n: yield tuple(cur); return
            if cur[i] is not None: yield from rec(i + 1, cur); return
            for j in range(i, n):
                if cur[j] is None and abs(d[j] - d[i]) < 1e-9 and deg[j] == (-deg[i]) % MOD:
                    cur[i] = j; cur[j] = i
                    yield from rec(i + 1, cur)
                    cur[i] = None; cur[j] = None
        yield from rec(m0, list(dual0) + [None] * (n - m0))
    # S.involutions pairs equal-dim objects of opposite degree; restrict to those matching dual0
    for dual in invs():
        for N in S.search(d, dual, 10**9, deg, MOD, preset=N0):
            # canonical form under permutations of the non-trivial components (same dim and degree)
            groups = {}
            for i in range(m0, n): groups.setdefault((round(d[i], 6), deg[i]), []).append(i)
            blocks = [groups[k] for k in sorted(groups)]
            best = None
            for perms in itertools.product(*[itertools.permutations(b) for b in blocks]):
                order = list(range(m0)) + [x for p in perms for x in p]
                t = tuple(N[order[a]][order[b]][order[c]] for a in range(n) for b in range(n) for c in range(n))
                if best is None or t < best: best = t
            if best in seen: continue
            ser, nil = adjoint_series(N, dual)
            P, ch, dd = krein(N)
            mn = min(P.real.flatten()); mi = max(abs(P.imag.flatten()))
            seen[best] = (nil, mn < -1e-9, mi > 1e-9)
            if verbose or (nil and (mn < -1e-9 or mi > 1e-9)):
                print('ring', len(seen), 'dual', dual, 'nil', nil, 'series', [len(s) for s in ser],
                      'min %.6f im %.1e' % (mn, mi), flush=True)
                if nil and mn < -1e-9: print('  NILPOTENT NON-RN', N, flush=True)
    v = list(seen.values())
    print('total', len(v), 'nilpotent', sum(a for a, b, c in v), 'nonRN', sum(b or c for a, b, c in v),
          'nilpotent&nonRN', sum(a and (b or c) for a, b, c in v))
