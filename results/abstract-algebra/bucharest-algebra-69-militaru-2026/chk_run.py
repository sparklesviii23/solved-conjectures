"""Independent checks for obstruction.md.  Usage: python -I chk_run.py SECTION
SECTION in: small (all groups |G|<=32 from the library tables), o72, o200, p3, p72c5, racks4
"""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from chk_core import *

HERE = os.path.dirname(os.path.abspath(__file__))


def normal_closure(G, xs):
    gens = set()
    for x in xs:
        for g in range(G.n):
            gens.add(G.conj(g, x))
    return G.closure(sorted(gens))


def verify_witness(G, TD, S, limit_extra=0):
    """Build X_S and check: rack axioms, faithful, G acts by automorphisms, Inn = G,
    brute-force |Aut(X_S)|.  Returns (ok, npoints, |Aut|, quandle?)."""
    op, act, rho = build_rack(G, TD, S)
    m = op.shape[0]
    if not is_rack(op):
        return (False, m, None, None, "not a rack")
    # faithful
    rows = {tuple(act[g].tolist()) for g in range(G.n)}
    if len(rows) != G.n:
        return (False, m, None, None, "not faithful")
    # G acts by automorphisms
    for g in G.gens():
        a = act[g]
        if not (a[op] == op[a[:, None], a[None, :]]).all():
            return (False, m, None, None, "G not by automorphisms")
    if G.closure(sorted(set(rho))) != G.full:
        return (False, m, None, None, "Inn != G")
    cnt = rack_automorphisms_count(op, limit=G.n + limit_extra)
    quandle = all(op[x, x] == x for x in range(m))
    return (cnt == G.n, m, cnt, quandle, "")


def search_witness(G, TD, quandle_only=False, maxA=2, maxU=40, maxtries=10**9):
    fams = TD.Z_families()
    if not fams:
        return None
    Z = TD.Z
    Uc = [t for t in TD.Ucand if (not quandle_only) or ((TD.types[t][0] >> TD.types[t][1]) & 1)]
    tried = 0
    Om = list(TD.Omega)
    # prefer class types (H = C(c)) for A, then others
    def is_class(t):
        H, c, _ = TD.types[t]
        return H == G.centraliser_of_set([c])
    Om.sort(key=lambda t: (not is_class(t), -popc(TD.types[t][0])))
    for fam in fams:
        choices = [[t for t in Uc if (TD.types[t][0] & Z) == K] for K in fam]
        if any(not ch for ch in choices):
            continue
        for U in itertools.islice(itertools.product(*choices), maxU):
            for r in range(0, maxA + 1):
                for A in itertools.combinations(Om, r):
                    for S in (list(U) + list(A), list(U) + [t for t in Om if t not in A]):
                        cvals = [TD.types[t][1] for t in S]
                        if normal_closure(G, cvals) != G.full:
                            continue
                        tried += 1
                        if tried > maxtries:
                            return dict(fail=True, tried=tried)
                        ok, m, cnt, q, why = verify_witness(G, TD, S)
                        if ok:
                            return dict(U=list(U), A=list(A), npts=m, aut=cnt, quandle=bool(q), tried=tried)
    return dict(fail=True, tried=tried)


def thm22_applies(G, TD):
    """Some z in Z\\1 lies in every admissible H."""
    Z = TD.Z
    for z in G.elems(Z):
        if z == G.e:
            continue
        if all((TD.types[t][0] >> z) & 1 for t in TD.adm):
            return True
    return False


def cor23_applies(G):
    Z = G.centre()
    for z in range(G.n):
        if z == G.e:
            continue
        if all((G.closure([g]) >> z) & 1 for g in range(G.n) if not (Z >> g) & 1):
            return True
    return False


def invariants(G):
    from collections import Counter
    oc = Counter(G.order(x) for x in range(G.n))
    Z = G.centre()
    return dict(Z=popc(Z), orders=dict(sorted(oc.items())), inv=oc.get(2, 0))


def sec_small():
    lib = json.load(open(os.path.join(HERE, "smallgroups_le32.json")))
    fails, realized, unresolved = [], [], []
    t0 = time.time()
    for n in range(1, 33):
        for k, T in enumerate(lib[str(n)]):
            G = Grp(T)
            G.check_axioms()
            if G.is_abelian():
                continue
            TD = TypeData(G)
            # Cor 3(b),(c) sanity on admissible types
            for t in TD.adm:
                H, c, _ = TD.types[t]
                Hg = G.subgroup_gens(H)
                CH = G.centraliser_of_set(Hg) if Hg else G.full
                ZH = H & CH
                assert CH == G.product_mask(ZH, TD.Z), (n, k, "Cor3b")
                assert (H & ~TD.Z) != 0, (n, k, "Cor3c")
            fams = TD.Z_families()
            lab = f"{n}_{k}"
            if not fams:
                fails.append((lab, invariants(G), thm22_applies(G, TD), cor23_applies(G)))
                print("FAIL(Z)", lab, fails[-1][1:], flush=True)
                continue
            w = search_witness(G, TD, quandle_only=True, maxA=1, maxU=3, maxtries=25)
            if w and not w.get("fail"):
                realized.append((lab, w))
                print("REAL", lab, w["npts"], w["aut"], w["quandle"], "tried", w["tried"], round(time.time() - t0), flush=True)
            else:
                w = decide_exact(G, TD, quandle_only=True)
                if not w.get("fail") and w["witness"][0]:
                    realized.append((lab, w))
                    print("REAL(exact)", lab, w["witness"], "Out", w["out"], flush=True)
                    continue
                unresolved.append((lab, w))
                print("UNRESOLVED", lab, w, flush=True)
    print("non-abelian (Z)-failures:", len(fails), [f[0] for f in fails])
    print("realized by verified quandle witness:", len(realized))
    print("unresolved:", [u[0] for u in unresolved])
    json.dump(dict(fails=fails, realized=realized, unresolved=unresolved),
              open(os.path.join(HERE, "chk_small_results.json"), "w"), default=str, indent=0)


def out_action(G, TD, auts, which):
    inn = inner_auts(G)
    reps = []           # coset reps of Inn in Aut
    seen = set()
    for a in auts:
        ta = tuple(a)
        if ta in seen:
            continue
        reps.append(a)
        # mark coset a*Inn
        for i in inn:
            seen.add(tuple(a[i[x]] for x in range(G.n)))
    perms = [tuple(TD.image_type(a, t) for t in which) for a in reps]
    return reps, perms


def sec_o72():
    i, j = q8_mats(3)
    G, els, idx = affine_group([i, j], 3)
    G.check_axioms()
    print("order", G.n, "Z", popc(G.centre()))
    TD = TypeData(G)
    print("admissible types:", len(TD.adm))
    for t in TD.adm:
        H, c, _ = TD.types[t]
        print("  |H| =", popc(H), "ord(c) =", G.order(c), "c in H:", bool((H >> c) & 1))
    auts = automorphisms(G)
    print("|Aut| =", len(auts), "|Inn| =", len(inner_auts(G)))
    reps, perms = out_action(G, TD, auts, TD.adm)
    print("|Out| =", len(reps))
    fixed = [t for k, t in enumerate(TD.adm) if all(p[k] == t for p in perms)]
    orbs = sorted({tuple(sorted({p[k] for p in perms})) for k in range(len(TD.adm))})
    print("Out-orbit sizes on admissible types:", sorted(len(o) for o in orbs))
    print("types fixed by all of Out:", len(fixed))
    # does some subset A of admissible types have stabiliser = Inn?
    good = []
    for r in range(len(TD.adm) + 1):
        for A in itertools.combinations(TD.adm, r):
            sA = set(A)
            stab = [p for p in perms if set(p[TD.adm.index(t)] for t in A) == sA]
            if len(stab) == 1:
                good.append(A)
    print("subsets A with trivial Out-stabiliser:", len(good))
    # P x C5 and P x C7 criterion via Theorem 1 by direct witness
    return G, TD


def sec_o200():
    i, j = q8_mats(5)
    G, els, idx = affine_group([i, j], 5)
    print("order", G.n, "Z", popc(G.centre()))
    t0 = time.time()
    TD = TypeData(G)
    print("subgroups", len(TD.subs), "admissible types", len(TD.adm), round(time.time() - t0, 1), "s")
    for t in TD.adm:
        H, c, _ = TD.types[t]
        print("  |H| =", popc(H), "ord(c) =", G.order(c))
    auts = automorphisms(G)
    print("|Aut| =", len(auts), "|Inn| =", len(inner_auts(G)))
    reps, perms = out_action(G, TD, auts, TD.adm)
    print("|Out| =", len(reps))
    triv = [r for r, p in zip(reps, perms) if list(p) == list(TD.adm)]
    print("Out elements fixing every admissible type:", len(triv))
    # sigma: v -> 2v, identity on Q
    I = ((1, 0), (0, 1))
    sig = [None] * G.n
    for k, (M, b) in enumerate(els):
        sig[k] = idx[(M, ((2 * b[0]) % 5, (2 * b[1]) % 5))]
    ok = all(sig[G.m(a, b)] == G.m(sig[a], sig[b]) for a in range(G.n) for b in G.gens())
    print("sigma homomorphism:", ok, "bijective:", len(set(sig)) == G.n,
          "inner:", tuple(sig) in inner_auts(G),
          "fixes all admissible types:", all(TD.image_type(sig, t) == t for t in TD.adm),
          "fixes all types:", all(TD.image_type(sig, t) == t for t in range(len(TD.types))))


def sec_p3():
    """Theorem 11 witnesses, p = 3 and p = 5: U = [<h>,h], A = {class type of w}."""
    for p in (3, 5):
        def hmul(x, y):
            a, b, c = x; d, e, f = y
            return ((a + d) % p, (b + e) % p, (c + f + a * e) % p)

        def mmul(x, y):
            x1, y1 = x; x2, y2 = y
            return ((x1 + pow(1 + p, y1, p * p) * x2) % (p * p), (y1 + y2) % p)
        Hs, he, hi = group_from_gens([(1, 0, 0), (0, 1, 0)], hmul, (0, 0, 0))
        Ms, me, mi = group_from_gens([(1, 0), (0, 1)], mmul, (0, 0))
        for name, G, u, a in (("Heis(%d)" % p, Hs, hi[(1, 0, 0)], hi[(0, 1, 0)]),
                              ("M%d" % p**3, Ms, mi[(0, 1)], mi[(1, 0)])):
            G.check_axioms()
            TD = TypeData(G)
            tU = TD.key[(G.closure([u]), u)]
            tA = TD.key[(G.centraliser_of_set([a]), a)]
            print(name, "order", G.n, "|Z|", popc(TD.Z), "U adm:", TD.types[tU][2],
                  "Z∩H=1:", (TD.types[tU][0] & TD.Z) == (1 << G.e),
                  "witness:", verify_witness(G, TD, [tU, tA]), flush=True)


def sec_p72c5():
    i, j = q8_mats(3)
    P, els, idx = affine_group([i, j], 3)
    for m in (5,):
        G = direct_product(P, cyclic(m))
        TD = TypeData(G)
        print("P x C%d" % m, G.n, "Z", popc(TD.Z), "adm", len(TD.adm), flush=True)
        # witness from Prop 12(c): U = [<i> x 1, (i,1)], A = {class type of (j,t)}
        ii = idx[(i, (0, 0))] * m
        jt = idx[(j, (0, 0))] * m + 1
        Hi = G.closure([ii])
        tU = TD.key[(Hi, ii)]
        tA = TD.key[(G.centraliser_of_set([jt]), jt)]
        print(" U admissible:", TD.types[tU][2], " A in Omega:", tA in TD.Omega)
        t0 = time.time()
        print(" witness:", verify_witness(G, TD, [tU, tA]), round(time.time() - t0, 1), "s")


def sec_racks4():
    """All racks on <=4 points: check necessary conditions of Theorem 1 on Aut(X)."""
    from itertools import permutations, product
    for m in range(1, 5):
        perms = list(permutations(range(m)))
        nr = 0; bad = 0
        for cols in product(perms, repeat=m):
            op = np.array(cols, dtype=np.int64).T     # op[x,y] = cols[y][x]
            if not is_rack(op):
                continue
            nr += 1
            # Aut(X) as permutation group
            auts = [p for p in perms if all(op[p[x], p[y]] == p[op[x, y]] for x in range(m) for y in range(m))]
            idx = {p: k for k, p in enumerate(auts)}
            T = [[idx[tuple(a[b[x]] for x in range(m))] for b in auts] for a in auts]
            G = Grp(T)
            TD = TypeData(G)
            Z = TD.Z
            # orbits and their types
            orbs = []
            seenp = set()
            for x in range(m):
                if x in seenp:
                    continue
                O = {p[x] for p in auts}; seenp |= O
                Hm = 0
                for k, p in enumerate(auts):
                    if p[x] == x:
                        Hm |= 1 << k
                c = idx[tuple(int(op[u, x]) for u in range(m))]
                orbs.append(TD.key[(Hm, c)])
            okdist = len(set(orbs)) == len(orbs)
            okadm = all(TD.types[t][2] for t in orbs)
            Ks = [TD.types[t][0] & Z for t in orbs if (TD.types[t][0] & Z) != Z]
            prod = 1
            inter = Z
            for K in Ks:
                prod *= popc(Z) // popc(K); inter &= K
            okZ = (prod == popc(Z)) and inter == (1 << G.e)
            if not (okdist and okadm and okZ):
                bad += 1
        print("m =", m, "labelled racks", nr, "violations", bad, flush=True)


def decide_exact(G, TD, quandle_only=True):
    """Exact Theorem-1 decision using Aut(G): for each (Z)-valid U (types), search A ⊆ Omega
    with trivial stabiliser in Stab_Out(U); then verify the witness X_S by brute force."""
    auts = automorphisms(G)
    allt = TD.adm
    reps, perms = out_action(G, TD, auts, allt)
    pos = {t: k for k, t in enumerate(allt)}
    Z = TD.Z
    Uc = [t for t in TD.Ucand if (not quandle_only) or ((TD.types[t][0] >> TD.types[t][1]) & 1)]
    Om = TD.Omega
    for fam in TD.Z_families():
        choices = [[t for t in Uc if (TD.types[t][0] & Z) == K] for K in fam]
        for U in itertools.product(*choices):
            sU = set(U)
            stab = [p for p in perms if {p[pos[t]] for t in U} == sU]
            # backtracking: choose A to kill stab
            best = None

            def rec(k, A, live):
                nonlocal best
                if best is not None:
                    return
                if len(live) == 1:
                    best = list(A); return
                if k == len(Om):
                    return
                t = Om[k]
                for take in (True, False):
                    A2 = A + [t] if take else A
                    # an element survives if it maps the decided part consistently
                    decided = set(Om[:k + 1]); sA = set(A2)
                    live2 = [p for p in live if all((p[pos[u]] in sA) == (u in sA)
                                                    for u in Om[:k + 1] if p[pos[u]] in decided)]
                    rec(k + 1, A2, live2)
            rec(0, [], stab)
            if best is not None:
                # final exact check of the stabiliser
                sA = set(best)
                st = [p for p in stab if {p[pos[t]] for t in best} == sA]
                assert len(st) == 1
                for S in (list(U) + best, list(U) + [t for t in Om if t not in sA]):
                    if normal_closure(G, [TD.types[t][1] for t in S]) == G.full:
                        return dict(U=list(U), A=best, out=len(reps), witness=verify_witness(G, TD, S))
    return dict(fail=True, out=len(reps))


def sec_unresolved():
    lib = json.load(open(os.path.join(HERE, "smallgroups_le32.json")))
    for lab in sys.argv[2:]:
        n, k = map(int, lab.split("_"))
        G = Grp(lib[str(n)][k])
        TD = TypeData(G)
        print(lab, decide_exact(G, TD), flush=True)


if __name__ == "__main__":
    sec = sys.argv[1]
    {"small": sec_small, "o72": sec_o72, "o200": sec_o200, "p3": sec_p3,
     "p72c5": sec_p72c5, "racks4": sec_racks4, "unres": sec_unresolved,
     "o392": lambda: None}[sec]()


def sec_o392():
    i, j = q8_mats(7)
    G, els, idx = affine_group([i, j], 7)
    t0 = time.time()
    TD = TypeData(G)
    print("order", G.n, "Z", popc(TD.Z), "subgroups", len(TD.subs), "admissible", len(TD.adm),
          round(time.time() - t0, 1), "s", flush=True)
    print(decide_exact(G, TD, quandle_only=True), round(time.time() - t0, 1), "s", flush=True)


if __name__ == "__main__" and sys.argv[1] == "o392":
    sec_o392()
