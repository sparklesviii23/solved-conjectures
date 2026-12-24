"""Rack versus quandle data in Theorem 1 (Proposition 14 of obstruction.md).

For every non-abelian group G with Z(G) != 1 in the given orders:
  * every quandle (Z)-family U' (types with c in H), up to a cap;
  * Gamma' = Stab_Aut(U') / Inn and, for each t in Z, Gamma'_t = Stab(t.U') (rack data, kink t);
  * reg(X) = "X has a regular orbit on the power set of Omega" (exact backtracking).
Reports rack-realisable, quandle-realisable, and the number of pairs (U', t) with reg(Gamma'_t)
but not reg(Gamma') (the remaining case of Proposition 14).
Usage: python -I chk_rq.py ORDERS...
"""
import sys, os, json, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk_core import *

HERE = os.path.dirname(os.path.abspath(__file__))
CAP_U = int(os.environ.get("CAP_U", "300"))
CAP_AUTCAND = 3_000_000


def aut_cost(G):
    from collections import Counter
    orders = [G.order(x) for x in range(G.n)]
    oc = Counter(orders)
    best = None
    for a in range(G.n):
        for b in range(a + 1, G.n):
            cost = oc[orders[a]] * oc[orders[b]]
            if best is not None and cost >= best:
                continue
            if G.closure([a, b]) == G.full:
                best = cost
    if best is not None:
        return best
    c = 1
    for g in G.gens():
        c *= oc[orders[g]]
    return c


def out_reps(G, auts):
    inn = inner_auts(G)
    reps, seen = [], set()
    for a in auts:
        if tuple(a) in seen:
            continue
        reps.append(a)
        for i in inn:
            seen.add(tuple(a[i[x]] for x in range(G.n)))
    return reps


def has_regular_orbit(perms, Om, pos):
    """Is there A ⊆ Om whose stabiliser among perms (identity included) is the identity only?"""
    triv = [p for p in perms if all(p[pos[t]] == t for t in Om)]
    if len(triv) > 1:
        return False
    found = [False]

    def rec(k, A, live):
        if found[0]:
            return
        if len(live) == 1:
            found[0] = True; return
        if k == len(Om):
            return
        decided = set(Om[:k + 1])
        for take in (True, False):
            A2 = A | {Om[k]} if take else A
            live2 = [p for p in live if all((p[pos[u]] in A2) == (u in A2)
                                            for u in Om[:k + 1] if p[pos[u]] in decided)]
            rec(k + 1, A2, live2)
            if found[0]:
                return
    rec(0, frozenset(), list(perms))
    return found[0]


def analyse(G):
    TD = TypeData(G)
    Z = TD.Z
    zl = G.elems(Z)
    auts = automorphisms(G)
    reps = out_reps(G, auts)
    pos = {t: k for k, t in enumerate(TD.adm)}
    perms = [tuple(TD.image_type(a, t) for t in TD.adm) for a in reps]
    zact = [tuple(a[z] for z in zl) for a in reps]
    zi = {z: k for k, z in enumerate(zl)}
    Uq = [t for t in TD.Ucand if (TD.types[t][0] >> TD.types[t][1]) & 1]
    Om = TD.Omega
    res = dict(out=len(reps), nU=0, rack=False, quandle=False, gap=0, ztriv=True)
    nU = 0
    for fam in TD.Z_families():
        choices = [[t for t in Uq if (TD.types[t][0] & Z) == K] for K in fam]
        for U in itertools.product(*choices):
            nU += 1
            if nU > CAP_U:
                res["capped"] = True
                break
            sU = set(U)
            idx = [k for k, p in enumerate(perms) if {p[pos[t]] for t in U} == sU]
            q = has_regular_orbit([perms[k] for k in idx], Om, pos)
            if q:
                res["quandle"] = True; res["rack"] = True
            for z in zl:
                sub = [perms[k] for k in idx if zact[k][zi[z]] == z]
                if len(sub) == len(idx):
                    continue
                res["ztriv"] = False
                if q:
                    continue          # Gamma'_t ≤ Gamma' already has a regular orbit
                if has_regular_orbit(sub, Om, pos):
                    res["rack"] = True; res["gap"] += 1
        if res.get("capped"):
            break
    res["nU"] = nU
    return res


def main():
    lib = json.load(open(os.path.join(HERE, "smallgroups_le32.json")))
    ext = json.load(open(os.path.join(HERE, "smallgroups_extra.json")))
    for n in map(int, sys.argv[1:]):
        src = lib if n <= 32 else ext
        for k, T in enumerate(src.get(str(n), [])):
            G = Grp(T)
            if G.is_abelian() or popc(G.centre()) == 1:
                continue
            lab = f"{n}_{k}"
            c = aut_cost(G)
            if c > CAP_AUTCAND:
                print(lab, "SKIP aut-cost", c, flush=True); continue
            t0 = time.time()
            r = analyse(G)
            print(lab, "|Z|=%d" % popc(G.centre()), "Out=%d" % r["out"],
                  "U'=%d%s" % (r["nU"], "+" if r.get("capped") else ""),
                  "rack" if r["rack"] else "-", "quandle" if r["quandle"] else "-",
                  "kink-moving" if not r["ztriv"] else "", "gapcases=%d" % r["gap"],
                  "%.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
