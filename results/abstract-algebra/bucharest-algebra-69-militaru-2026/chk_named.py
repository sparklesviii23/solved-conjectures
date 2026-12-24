"""Own constructions of the named failures, (Z)-test, invariants; Cor 7 test on the 14 library
failures.  Usage: python -I chk_named.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from collections import Counter
from chk_core import *

HERE = os.path.dirname(os.path.abspath(__file__))


def quotient_central(G, N):
    """G / N for a central subgroup N (bitmask)."""
    lab = [-1] * G.n
    reps = []
    for g in range(G.n):
        if lab[g] == -1:
            k = len(reps); reps.append(g)
            for z in G.elems(N):
                lab[G.m(g, z)] = k
    T = [[lab[G.m(a, b)] for b in reps] for a in reps]
    return Grp(T)


def q8():
    i, j = q8_mats(3)
    G, els, idx = group_from_gens([i, j], lambda A, B: matmul(A, B, 3), ((1, 0), (0, 1)))
    return G, els, idx, i, j


def invariants(G):
    oc = Counter(G.order(x) for x in range(G.n))
    return popc(G.centre()), dict(sorted(oc.items()))


def cor7_excludes(G):
    """Corollary 7 of obstruction.md: no family K_1..K_r <= Z, each containing a member of
    M = {<g> ∩ Z : g not in Z}, with Z -> prod Z/K_i bijective."""
    Z = G.centre()
    zs = popc(Z)
    M = {G.closure([g]) & Z for g in range(G.n) if not (Z >> g) & 1}
    # subgroups of Z
    subsZ = set()
    zl = G.elems(Z)
    for r in range(0, 4):
        for gs in itertools.combinations(zl, r):
            subsZ.add(G.closure(list(gs)) if gs else 1 << G.e)
    Ks = [K for K in subsZ if K != Z and any((m & K) == m for m in M)]

    def rec(start, prod, inter):
        if prod == zs:
            return inter == (1 << G.e)
        for i in range(start, len(Ks)):
            d = zs // popc(Ks[i])
            if zs % (prod * d) == 0 and rec(i + 1, prod * d, inter & Ks[i]):
                return True
        return False
    return not rec(0, 1, Z)


def main():
    out = []
    Q, qe, qi, i, j = q8()
    # Q8 x C4
    G = direct_product(Q, cyclic(4)); out.append(("Q8xC4", G))
    # Dic6 = <a, x | a^12, x^2 = a^6, x a x^-1 = a^-1>
    def dmul(u, v):
        (x1, y1), (x2, y2) = u, v
        x = (x1 + (x2 if y1 == 0 else -x2)) % 12
        y = y1 + y2
        if y == 2:
            x = (x + 6) % 12; y = 0
        return (x, y)
    G, _, _ = group_from_gens([(1, 0), (0, 1)], dmul, (0, 0)); out.append(("Dic6", G))
    # 32_40: <a,b | a^8, b^4 = a^4, b a b^-1 = a^3>
    def m40(u, v):
        (x1, y1), (x2, y2) = u, v
        x = (x1 + pow(3, y1, 8) * x2) % 8
        y = y1 + y2
        if y >= 4:
            y -= 4; x = (x + 4) % 8
        return (x, y)
    G, _, _ = group_from_gens([(1, 0), (0, 1)], m40, (0, 0)); out.append(("<a,b|a8,b4=a4,bab-1=a3>", G))
    # 32_33: C4 x| Q8, i acts trivially, j by inversion
    Iel = qe[0]
    ci = qe[qi[i]]
    sub_i = {qe[k] for k in Q.elems(Q.closure([qi[i]]))}
    def m33(u, v):
        (k1, q1), (k2, q2) = u, v
        s = 1 if q1 in sub_i else -1
        return ((k1 + s * k2) % 4, matmul(q1, q2, 3))
    G, _, _ = group_from_gens([(1, Iel), (0, i), (0, j)], m33, (0, Iel)); out.append(("C4:Q8 (ker <i>)", G))
    # 2^{1+4}_- = Q8 o D8
    def dihmul(u, v):
        (r1, s1), (r2, s2) = u, v
        return ((r1 + (r2 if s1 == 0 else -r2)) % 4, (s1 + s2) % 2)
    D8, de, di = group_from_gens([(1, 0), (0, 1)], dihmul, (0, 0))
    QD = direct_product(Q, D8)
    minus1 = qi[((2, 0), (0, 2))]
    zD = di[(2, 0)]
    N = QD.closure([minus1 * D8.n + zD])
    G = quotient_central(QD, N); out.append(("Q8oD8", G))
    # 2^{1+4}_+ = D8 o D8 (claimed realised)
    DD = direct_product(D8, D8)
    G = quotient_central(DD, DD.closure([zD * D8.n + zD])); out.append(("D8oD8 (plus type)", G))
    for name, G in out:
        G.check_axioms()
        TD = TypeData(G)
        fams = TD.Z_families()
        print(name, "order", G.n, "inv", invariants(G), "(Z)-families:", len(fams), flush=True)
    # Cor 7 on the 14 library failures listed in obstruction.md
    lib = json.load(open(os.path.join(HERE, "smallgroups_le32.json")))
    ids = ["8_4", "16_8", "16_13", "24_9", "24_11", "32_12", "32_30", "32_33", "32_40", "32_41",
           "32_44", "32_45", "32_46", "32_50"]
    for lab in ids:
        n, k = map(int, lab.split("_"))
        G = Grp(lib[str(n)][k])
        print(lab, "inv", invariants(G), "Cor7 excludes:", cor7_excludes(G), flush=True)


if __name__ == "__main__":
    main()
