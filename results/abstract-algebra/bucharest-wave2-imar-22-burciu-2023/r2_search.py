# Backtracking search for commutative fusion rings of a given integral type and involution.
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
# For each ring found: check axioms, adjoint series (nilpotency), dual (Krein) numbers numerically.
# usage: python r2_search.py "1,1,1,1,2,2,2" [maxsol]
import sys, itertools, numpy as np
from r2_lib import check_ring, adjoint_series, krein

def involutions(d):
    n = len(d)
    def rec(i, cur):
        if i == n: yield tuple(cur); return
        if cur[i] is not None: yield from rec(i + 1, cur); return
        for j in range(i, n):
            if cur[j] is None and abs(d[j] - d[i]) < 1e-9 and DEG[j] == (-DEG[i]) % MOD and (i > 0 or j == 0):
                cur[i] = j; cur[j] = i
                yield from rec(i + 1, cur)
                cur[i] = None; cur[j] = None
    yield from rec(0, [None] * n)

def vectors(target, d, fixed, allowed):
    # nonnegative integer vectors v (index 1..n-1) with sum v_k d_k = target, respecting fixed entries
    n = len(d)
    out = []
    def rec(k, rem, v):
        if k == n:
            if abs(rem) < 1e-9: out.append(tuple(v))
            return
        if not allowed[k]:
            v.append(0); rec(k + 1, rem, v); v.pop(); return
        if fixed[k] is not None:
            if fixed[k] * d[k] <= rem + 1e-9:
                v.append(fixed[k]); rec(k + 1, rem - fixed[k] * d[k], v); v.pop()
            return
        for c in range(int(rem / d[k] + 1e-9) + 1):
            v.append(c); rec(k + 1, rem - c * d[k], v); v.pop()
    rec(1, target, [])
    return out

def search(d, dual, maxsol=10**9, deg=None, mod=1, preset=None):
    if deg is None: deg = [0] * len(d)
    n = len(d)
    T = {}  # key: sorted triple of indices (a,b,c) meaning N_ab^{c*}
    def key(a, b, c): return tuple(sorted((a, b, c)))
    def getN(i, j, k):  # N_ij^k
        return T.get(key(i, j, dual[k]))
    def setN(i, j, k, v, undo):
        kk = key(i, j, dual[k]); kd = key(dual[i], dual[j], k)
        for q in {kk, kd}:
            if q in T:
                if T[q] != v: return False
            else:
                T[q] = v; undo.append(q)
        return True
    m0 = len(preset) if preset else 0
    pairs = [(i, j) for i in range(1, n) for j in range(i, n) if j >= m0]
    pairs.sort(key=lambda p: (p[1] != dual[p[0]], p))
    rows = {}
    sols = []
    def norm_ok(i, j):
        a = rows.get((i, j)); b = rows.get(tuple(sorted((i, dual[i])))); c = rows.get(tuple(sorted((j, dual[j]))))
        if a is None or b is None or c is None: return True
        # sum_k N_ij^k^2 == sum_k N_{i i*}^k N_{j j*}^k  (k ranges over all, unit included)
        lhs = sum(x * x for x in a); rhs = sum(x * y for x, y in zip(b, c))
        return lhs == rhs
    def full(i, j):
        return [getN(i, j, k) for k in range(n)]
    def rec(p):
        if len(sols) >= maxsol: return
        if p == len(pairs):
            N = [[[0] * n for _ in range(n)] for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    for k in range(n):
                        if i == 0: N[i][j][k] = 1 if j == k else 0
                        elif j == 0: N[i][j][k] = 1 if i == k else 0
                        else: N[i][j][k] = getN(min(i, j), max(i, j), k)
            if check_ring(N, dual) == 'ok': sols.append(N)
            return
        i, j = pairs[p]
        unitc = 1 if j == dual[i] else 0
        fixed = [None] + [getN(i, j, k) for k in range(1, n)]
        allowed = [deg[k] == (deg[i] + deg[j]) % mod for k in range(n)]
        for v in vectors(d[i] * d[j] - unitc, d, fixed, allowed):
            undo = []; ok = True
            for k in range(1, n):
                if not setN(i, j, k, v[k - 1], undo): ok = False; break
            if ok:
                rows[(i, j)] = (unitc,) + v
                if all(norm_ok(a, b) for (a, b) in rows):
                    rec(p + 1)
                del rows[(i, j)]
            for q in undo: del T[q]
    # unit entries: N_{0 j}^k handled implicitly; T with a 0 index: T(0,b,c)=delta_{c,b*}
    for b in range(n):
        for c in range(n):
            T[key(0, b, c)] = 1 if c == dual[b] else 0
    if preset:
        for i in range(m0):
            for j in range(m0):
                for k in range(m0):
                    T[key(i, j, dual[k])] = preset[i][j][k]
                    rows[tuple(sorted((i, j)))] = tuple(preset[i][j]) + (0,) * (n - m0)
    rec(0)
    return sols

def canon(N, d):
    # crude isomorphism invariant: sorted multiset of fusion matrix spectra not used; use sorted tuple of row data under perms of equal dims
    n = len(N)
    groups = {}
    for i in range(1, n): groups.setdefault((round(d[i], 6), DEG[i]), []).append(i)
    best = None
    blocks = [groups[k] for k in sorted(groups)]
    for perms in itertools.product(*[itertools.permutations(b) for b in blocks]):
        order = [0] + [x for p in perms for x in p]
        t = tuple(N[order[a]][order[b]][order[c]] for a in range(n) for b in range(n) for c in range(n))
        if best is None or t < best: best = t
    return best

if __name__ == '__main__':
    from math import sqrt
    comps = sys.argv[1].split('|')
    d = []; deg = []
    for g, c in enumerate(comps):
        for x in c.split(','):
            d.append(eval(x, {'sqrt': sqrt})); deg.append(g)
    MOD = len(comps); DEG = deg
    globals()['MOD'] = MOD; globals()['DEG'] = DEG
    maxsol = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
    seen = {}; verbose = len(sys.argv) > 3
    for dual in involutions(d):
        for N in search(d, dual, maxsol, deg, MOD):
            c = canon(N, d)
            if c in seen: continue
            ser, nil = adjoint_series(N, dual)
            P, ch, dd = krein(N)
            mn = min(P.real.flatten()); mi = max(abs(P.imag.flatten()))
            seen[c] = (nil, mn < -1e-9, mi > 1e-9)
            if verbose or (nil and (mn < -1e-9 or mi > 1e-9)):
                print('ring', len(seen), 'dual', ''.join(map(str, dual)), 'nil', nil, 'series', [len(s) for s in ser],
                      'min %.6f im %.1e' % (mn, mi), flush=True)
                if nil and mn < -1e-9: print('  NILPOTENT NON-RN', N, flush=True)
    v = list(seen.values())
    print('total', len(v), 'nilpotent', sum(a for a, b, c in v), 'nonRN', sum(b or c for a, b, c in v),
          'nilpotent&nonRN', sum(a and (b or c) for a, b, c in v))
