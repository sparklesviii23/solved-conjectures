"""Independent test of the necessary conditions of Theorem 1 on actual racks:
enumerate all racks on n <= 5 points (labelled, then one per isomorphism class),
compute G = Aut(X) by brute force, and check
  (K) the kink map x -> x<|x is central in G and r_x in G_x * kink,
  (D) the G-orbits have pairwise non-conjugate types (G_x, r_x),
  (A) every type is admissible: N_G(G_x) cap C_G(r_x) = G_x Z(G),
  (C) C_G(G_x) = Z(G_x) Z(G),
  (Z) Z(G) -> prod over orbits Z(G)/(Z(G) cap G_x) is bijective,
  (O) every automorphism of the abstract group G preserving the set of types is inner.
Also counts racks/quandles up to isomorphism (1,2,6,19,74 and 1,1,3,7,22 expected).
Usage: python -I obs_validate.py [nmax]"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *

def racks(n):
    perms = list(itertools.permutations(range(n)))
    out = []
    def comp(a, b): return tuple(a[b[i]] for i in range(n))
    def inv(a):
        r = [0] * n
        for i, x in enumerate(a): r[x] = i
        return tuple(r)
    r = [None] * n
    def ok(y, z):
        # r_{r_z(y)} = r_z r_y r_z^-1 if all defined
        w = r[z][y]
        if r[w] is None: return True
        return r[w] == comp(comp(r[z], r[y]), inv(r[z]))
    def rec(k):
        if k == n:
            out.append(tuple(r)); return
        for p in perms:
            r[k] = p
            good = True
            for y in range(k + 1):
                for z in range(k + 1):
                    if not ok(y, z):
                        good = False; break
                if not good: break
            if good: rec(k + 1)
        r[k] = None
    rec(0)
    return out

def all_auts(op):
    n = len(op)
    res = []
    for p in itertools.permutations(range(n)):
        if all(p[op[x][y]] == op[p[x]][p[y]] for x in range(n) for y in range(n)):
            res.append(p)
    return res

def canon(op):
    n = len(op)
    best = None
    for p in itertools.permutations(range(n)):
        pinv = [0] * n
        for i, x in enumerate(p): pinv[x] = i
        t = tuple(tuple(p[op[pinv[x]][pinv[y]]] for y in range(n)) for x in range(n))
        if best is None or t < best: best = t
    return best

if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    for n in range(1, nmax + 1):
        seen = set(); nq = 0; bad = 0
        for R in racks(n):
            op = [[R[y][x] for y in range(n)] for x in range(n)]  # x <| y = r_y(x)
            c = canon(op)
            if c in seen: continue
            seen.add(c)
            if all(op[x][x] == x for x in range(n)): nq += 1
            A = all_auts(op)
            idx = {a: i for i, a in enumerate(A)}
            T = [[idx[tuple(a[b[i]] for i in range(n))] for b in A] for a in A]
            G = Grp(T)
            rel = [idx[R[y]] for y in range(n)]           # r_y as element of G
            kink = tuple(op[x][x] for x in range(n))
            ok = True
            Z = G.center()
            if kink not in idx or idx[kink] not in Z: ok = False
            stab = [frozenset(i for i, a in enumerate(A) if a[x] == x) for x in range(n)]
            kinv = [0] * n
            for i, y in enumerate(kink): kinv[y] = i
            for x in range(n):
                if ok and G.m(idx[tuple(kinv)], rel[x]) not in stab[x]: ok = False
            orbits = sorted(set(frozenset(a[x] for a in A) for x in range(n)), key=min)
            reps = [min(O) for O in orbits]
            types = [(stab[x], rel[x]) for x in reps]
            for i in range(len(reps)):
                for j in range(i + 1, len(reps)):
                    if any(G.conj_sub(g, types[j][0]) == types[i][0] and G.conj(g, types[j][1]) == types[i][1] for g in range(G.n)):
                        ok = False  # (D)
            for (H, c) in types:
                NC = frozenset(g for g in G.normalizer(H) if G.m(g, c) == G.m(c, g))
                HZ = frozenset(G.m(h, z) for h in H for z in Z)
                if NC != HZ: ok = False  # (A)
                CH = G.centralizer(H)
                ZH = frozenset(h for h in H if all(G.m(h, k) == G.m(k, h) for k in H))
                if CH != frozenset(G.m(h, z) for h in ZH for z in Z): ok = False  # (C)
            prod = 1; inter = set(Z)
            for (H, c) in types:
                prod *= len(Z) // len(Z & H); inter &= H
            if not (prod == len(Z) and len(inter) == 1): ok = False  # (Z)
            if G.n <= 48:
                auts = automorphisms(G)
                inner = {tuple(G.conj(g, x) for x in range(G.n)) for g in range(G.n)}
                def typeclass(H, c):
                    return frozenset((G.conj_sub(g, H), G.conj(g, c)) for g in range(G.n))
                tset = set(typeclass(H, c) for (H, c) in types)
                for phi in auts:
                    img = set(typeclass(frozenset(phi[h] for h in H), phi[c]) for (H, c) in types)
                    if img == tset and phi not in inner: ok = False  # (O)
            if not ok:
                bad += 1
                print("FAILED on rack", op)
        print("n=%d racks=%d quandles=%d violations=%d" % (n, len(seen), nq, bad), flush=True)
