"""Order 64, decomposable non-abelian groups: G = G1 x ... x Gr (r >= 2), the factors indecomposable
2-groups from smallgroups_le32.json.  By Krull-Schmidt, distinct multisets of factors give
non-isomorphic groups.  For each G: the (Z) test of Theorem 1, the Thm 2.2 test of the source, and,
when (Z) holds, a quandle witness X_S with |Aut(X_S)| = |G| counted by brute force.
Usage: python -I chk_o64prod.py [start] [stop]"""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chk_core
from chk_core import *
import chk_run

chk_core.automorphisms = automorphisms_bt
chk_run.automorphisms = automorphisms_bt

HERE = os.path.dirname(os.path.abspath(__file__))


def is_indecomposable(G):
    if G.n == 1:
        return False
    subs = G.subgroups()
    normal = [H for H in subs if all(G.conj_mask(g, H) == H for g in G.gens())]
    for N in normal:
        for M in normal:
            if N != (1 << G.e) and M != (1 << G.e) and (N & M) == (1 << G.e) and popc(N) * popc(M) == G.n:
                return False
    return True


def factor_list():
    lib = json.load(open(os.path.join(HERE, "smallgroups_le32.json")))
    ind = []
    for n in (2, 4, 8, 16, 32):
        for k, T in enumerate(lib[str(n)]):
            G = Grp(T)
            if is_indecomposable(G):
                ind.append((f"{n}_{k}", G))
    return ind


def products(ind):
    out = []
    def rec(start, order, chosen):
        if order == 64:
            if len(chosen) >= 2:
                out.append(list(chosen))
            return
        for i in range(start, len(ind)):
            n = ind[i][1].n
            if 64 % (order * n) == 0:
                rec(i, order * n, chosen + [i])
    rec(0, 1, [])
    return out


def main():
    ind = factor_list()
    prods = products(ind)
    nonab = [p for p in prods if not all(ind[i][1].is_abelian() for i in p)]
    print("indecomposable 2-groups of order <= 32:", len(ind), "; non-abelian decomposable groups of order 64:", len(nonab), flush=True)
    a = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    b = int(sys.argv[2]) if len(sys.argv) > 2 else len(nonab)
    for p in nonab[a:b]:
        name = " x ".join(ind[i][0] for i in p)
        G = ind[p[0]][1]
        for i in p[1:]:
            G = direct_product(G, ind[i][1])
        t0 = time.time()
        TD = TypeData(G, lazy=True)
        fams = TD.Z_families()
        th = chk_run.thm22_applies(G, TD)
        if not fams:
            print(name, "|Z|=%d" % popc(TD.Z), "NOT (Z) -> not Aut(rack);", "Thm2.2 applies:", th, "%.0fs" % (time.time() - t0), flush=True)
            continue
        w = None if os.environ.get("EXACT") else chk_run.search_witness(G, TD, quandle_only=True, maxA=1, maxU=3, maxtries=15)
        if w and not w.get("fail"):
            print(name, "|Z|=%d" % popc(TD.Z), "quandle witness", w["npts"], "pts, |Aut| =", w["aut"], "%.0fs" % (time.time() - t0), flush=True)
            continue
        if os.environ.get("EXACT"):
            try:
                auts = automorphisms_bt(G, limit=int(os.environ.get("AUTLIM", "40000")))
            except TooMany:
                print(name, "|Z|=%d" % popc(TD.Z), "(Z) holds; (O) undecided: |Aut| too large", "%.0fs" % (time.time() - t0), flush=True)
                continue
            chk_run.automorphisms = lambda H: auts
            r = chk_run.decide_exact(G, TD, quandle_only=True)
            if not r.get("fail"):
                print(name, "|Z|=%d" % popc(TD.Z), "|Aut|=%d" % len(auts), "quandle witness", r["witness"], "%.0fs" % (time.time() - t0), flush=True)
            else:
                r2 = chk_run.decide_exact(G, TD, quandle_only=False)
                print(name, "|Z|=%d" % popc(TD.Z), "|Aut|=%d" % len(auts), "EXACT: no quandle data;",
                      "rack data:", "none" if r2.get("fail") else r2["witness"], "%.0fs" % (time.time() - t0), flush=True)
            continue
        print(name, "|Z|=%d" % popc(TD.Z), "(Z) holds; no quick witness; exact search needed", "%.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
