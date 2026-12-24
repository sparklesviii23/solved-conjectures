"""Search for realizations of G via the augmented-rack criterion (Theorem C of
constructions.md): a set S of pairwise inequivalent admissible types (K,c) with
 (N3) Z(G) -> prod Z(G)/(Z(G) cap K) surjective,
 (N4) intersection of the cores of the K trivial,
 (gen) the classes of the c generate G,
 (stab) every automorphism of G permuting the type-classes of S is inner.
Then Aut(X_S) = G.  Every candidate is re-checked by an exact count of Aut(X_S).
"""
import itertools, random
from groups import automorphisms, isomorphisms
AUT_LIMIT = 30000
from rack import augmented_rack, count_automorphisms, is_rack, is_quandle, rack_aut_generators_check


def type_key(G, K, c):
    best = None
    for g in range(G.n):
        k = (tuple(sorted(G.conj(g, x) for x in K)), G.conj(g, c))
        if best is None or k < best:
            best = k
    return best


def setup(G, types):
    """Admissible types and the permutation group induced by Aut(G) on their classes
    (computed from a generating set of Aut(G), then closed under composition)."""
    adm = [t for t in types if t['adm']]
    look = {}
    for i, t in enumerate(adm):
        for g in range(G.n):
            look[(frozenset(G.conj(g, x) for x in t['K']), G.conj(g, t['c']))] = i
        t['key'] = type_key(G, t['K'], t['c'])
    A = []
    for th in isomorphisms(G, G):
        A.append(tuple(th))
        if len(A) > AUT_LIMIT:
            return adm, None, None
    # generating set of Aut(G)
    def closure(gens, n):
        idp = tuple(range(n))
        seen = {idp}
        frontier = [idp]
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = tuple(g[x[i]] for i in range(n))
                    if y not in seen:
                        seen.add(y)
                        new.append(y)
            frontier = new
        return seen
    gens = []
    grp = {tuple(range(G.n))}
    for th in A:
        if th not in grp:
            gens.append(th)
            grp = closure(gens, G.n)
        if len(grp) == len(A):
            break
    tgens = []
    for th in gens:
        tgens.append(tuple(look[(frozenset(th[x] for x in t['K']), th[t['c']])] for t in adm))
    perms = closure(tgens, len(adm))
    return adm, list(perms), len(A)


def stab(perms, S):
    S = set(S)
    return [p for p in perms if all(p[i] in S for i in S)]


def generated(G, adm, S):
    els = set()
    for i in S:
        if 'cls' not in adm[i]:
            c = adm[i]['c']
            adm[i]['cls'] = frozenset(G.conj(g, c) for g in range(G.n))
        els |= adm[i]['cls']
    return len(G.closure(els)) == G.n


def surj(G, Ks):
    Z = G.center()
    inter = set(Z)
    prod = 1
    for K in Ks:
        ZK = Z & K
        inter &= ZK
        prod *= len(Z) // len(ZK)
    return len(Z) // len(inter) == prod


def faithful(G, adm, S):
    inter = set(range(G.n))
    for i in S:
        inter &= adm[i]['core']
    return len(inter) == 1


def search_C(G, types, quandle_only=True, restarts=60, maxpts=400, seed=1):
    rnd = random.Random(seed)
    adm, perms, nA = setup(G, types)
    if perms is None:
        return None, dict(aut_too_large=True)
    Z = G.center()
    nInn = G.n // len(Z)
    info = dict(nAut=nA, nOut=nA // nInn, n_perm=len(perms))
    if len(perms) * nInn != nA:
        info['kernel'] = nA // nInn // len(perms)  # outer automorphisms fixing every type
        return None, info
    idx = [i for i, t in enumerate(adm) if t['quandle'] or not quandle_only]
    mov = [i for i in idx if not adm[i]['zin']]
    zin = [i for i in idx if adm[i]['zin']]
    # candidate moving parts
    from search import moving_sets
    if len(Z) == 1:
        Alist = [()]
    else:
        pos = {id(adm[i]): i for i in mov}
        Alist = [tuple(pos[id(t)] for t in A) for A in moving_sets(G, [adm[i] for i in mov], limit=5000)]
    if not Alist:
        return None, info
    best = None
    if len(perms) > 300:
        restarts = min(restarts, 6)
    for rs in range(restarts):
        Aset = list(rnd.choice(Alist)) if rs else list(min(Alist, key=lambda a: sum(adm[i]['size'] for i in a)))
        S = list(Aset)
        pool = sorted(zin, key=lambda i: adm[i]['size'])[:80]
        rest = [i for i in zin if i not in pool]
        if rs and rest:
            pool += rnd.sample(rest, min(40, len(rest)))
        # greedy: reach faithful + generated + trivial stabiliser
        for step in range(40):
            ok = faithful(G, adm, S) and generated(G, adm, S)
            st = stab(perms, S)
            if ok and len(st) == 1:
                break
            # candidates: score
            cand = []
            # heuristic score: stabiliser computed inside the current stabiliser (exact check at the end)
            fS, gS = faithful(G, adm, S), generated(G, adm, S)
            for i in pool:
                if i in S:
                    continue
                S2 = S + [i]
                sc = (0 if (fS or faithful(G, adm, S2)) else 1) + (0 if (gS or generated(G, adm, S2)) else 1)
                cand.append((len(stab(st, S2)) + 100000 * sc, adm[i]['size'] + rnd.random() * (3 if rs else 0), i))
            if not cand:
                break
            cand.sort()
            # randomise among near-best
            top = [c for c in cand if c[0] == cand[0][0]]
            pick = top[0] if rs == 0 else rnd.choice(top[:4])
            S.append(pick[2])
        if faithful(G, adm, S) and generated(G, adm, S) and len(stab(perms, S)) == 1:
            pts = sum(adm[i]['size'] for i in S)
            if pts <= maxpts and (best is None or pts < best[0]):
                best = (pts, sorted(S))
    if best is None:
        return None, info
    S = best[1]
    data = [(adm[i]['K'], adm[i]['c']) for i in S]
    R, act, dval = augmented_rack(G, data)
    cnt = count_automorphisms(R, bound=G.n)
    info['count'] = cnt
    if cnt != G.n:
        info['mismatch'] = True
        return None, info
    assert is_rack(R) and rack_aut_generators_check(G, act, R)
    return dict(data=[dict(K=sorted(adm[i]['K']), c=adm[i]['c'], size=adm[i]['size']) for i in S],
                npts=len(R), quandle=is_quandle(R), dgen=True, table=R, method='thmC'), info
