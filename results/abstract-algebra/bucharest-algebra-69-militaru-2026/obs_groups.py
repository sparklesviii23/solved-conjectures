"""Constructions of specific groups as Cayley tables, and loading of the
order <= 32 library (smallgroups_le32.json, read only)."""
import json, os, itertools
from obs_core import Grp

HERE = os.path.dirname(os.path.abspath(__file__))


def from_perms(gens, name=""):
    gens = [tuple(g) for g in gens]
    deg = len(gens[0])
    e = tuple(range(deg))
    els = [e]
    idx = {e: 0}
    k = 0
    while k < len(els):
        x = els[k]
        for g in gens:
            y = tuple(g[x[i]] for i in range(deg))  # g after x
            if y not in idx:
                idx[y] = len(els)
                els.append(y)
        k += 1
    n = len(els)
    T = [[idx[tuple(a[b[i]] for i in range(deg))] for b in els] for a in els]  # a*b = a after b
    return Grp(T, name), els


def library(maxorder=32):
    d = json.load(open(os.path.join(HERE, "smallgroups_le32.json")))
    out = []
    for n in sorted(d, key=int):
        if int(n) > maxorder:
            continue
        for k, T in enumerate(d[n]):
            out.append((int(n), k, Grp(T, "G%s_%d" % (n, k))))
    return out


def mat_group(mats, p, affine=True):
    """Affine group F_p^d : <mats> acting on F_p^d (as permutations of p^d points)."""
    d = len(mats[0])
    pts = list(itertools.product(range(p), repeat=d))
    pidx = {v: i for i, v in enumerate(pts)}
    gens = []
    for A in mats:
        gens.append([pidx[tuple(sum(A[r][s] * v[s] for s in range(d)) % p for r in range(d))] for v in pts])
    if affine:
        for s in range(d):
            gens.append([pidx[tuple((v[r] + (1 if r == s else 0)) % p for r in range(d))] for v in pts])
    return from_perms(gens)


def q8_in_sl2(p):
    """Generators of a quaternion subgroup Q8 of SL(2,p), p odd."""
    # find a, b with a^2 + b^2 = -1
    for a in range(p):
        for b in range(p):
            if (a * a + b * b + 1) % p == 0:
                i = [[0, p - 1], [1, 0]]
                j = [[a, b], [b, (p - a) % p]]
                return [i, j]
    raise ValueError


def C3sq_Q8():
    G, _ = mat_group(q8_in_sl2(3), 3)
    G.name = "C3^2:Q8"
    return G


def dicyclic(n):
    # Dic_n inside Sym(4n) via regular representation of the presentation
    # elements a^k b^e, k mod 2n, e in {0,1}
    N = 4 * n
    def el(k, e):
        return (k % (2 * n)) + 2 * n * e
    def mul(x, y):
        k1, e1 = x % (2 * n), x // (2 * n)
        k2, e2 = y % (2 * n), y // (2 * n)
        if e1 == 0:
            return el(k1 + k2, e2)
        # a^k1 b a^k2 b^e2 = a^(k1-k2) b b^e2
        if e2 == 0:
            return el(k1 - k2, 1)
        return el(k1 - k2 + n, 0)  # b^2 = a^n
    T = [[mul(x, y) for y in range(N)] for x in range(N)]
    return Grp(T, "Dic%d" % n)


def direct_product(G, H, name=""):
    n, m = G.n, H.n
    T = [[G.T[a // m][b // m] * m + H.T[a % m][b % m] for b in range(n * m)] for a in range(n * m)]
    return Grp(T, name or (G.name + "x" + H.name))


def cyclic(n):
    return Grp([[(a + b) % n for b in range(n)] for a in range(n)], "C%d" % n)
