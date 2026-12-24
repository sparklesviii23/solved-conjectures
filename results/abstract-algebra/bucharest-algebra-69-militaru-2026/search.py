"""For every group of order <= N (default 32): admissible orbit types, the
Theorem 2.2 test, the orbit-separation test (N*), and a search for an augmented
rack / quandle X with |Aut(X)| = |G| (exact backtracking count).

Usage: python -I search.py [maxorder] [maxtries]
Writes search_results.json and prints one line per group.
"""
import sys, os, json, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import load_library
from rack import augmented_rack, is_rack, is_quandle, count_automorphisms, rack_aut_generators_check
from names import describe
from thmc import search_C


def orbit_types(G):
    """Representatives (K, c) of G-classes of pairs with c in C_G(K), plus admissibility."""
    Z = G.center()
    out = []
    for K in G.subgroup_classes():
        NK = G.normalizer(K)
        CK = G.centralizer(K)
        KZ = G.closure(K | Z)
        seen = set()
        for c in sorted(CK):
            if c in seen:
                continue
            seen |= {G.conj(g, c) for g in NK}
            Cc = G.centralizer([c])
            adm = (NK & Cc) <= KZ
            out.append(dict(K=K, c=c, adm=adm, quandle=(c in K), size=G.n // len(K),
                            core=G.core(K), zin=(Z <= K)))
    return out


def thm22_excluded(G, types):
    Z = G.center()
    adm = [t for t in types if t['adm']]
    for z in Z:
        if z == G.e:
            continue
        if all(z in t['K'] for t in adm):
            return True, z
    return False, None


def surj(G, Ks):
    Z = G.center()
    inter = set(Z)
    prod = 1
    for K in Ks:
        ZK = Z & K
        inter &= ZK
        prod *= len(Z) // len(ZK)
    return len(Z) // len(inter) == prod


def faithful(G, cores):
    inter = set(range(G.n))
    for C in cores:
        inter &= C
    return len(inter) == 1


def nstar(G, types, quandle_only=False):
    """Necessary condition N*: a set A of admissible types with Z not in K,
    Z -> prod Z/(Z cap K) surjective, and all cores (with all admissible
    Z-containing types) intersecting trivially.  Returns a witness A or None."""
    Z = G.center()
    adm = [t for t in types if t['adm'] and (t['quandle'] or not quandle_only)]
    zin = [t for t in adm if t['zin']]
    mov = [t for t in adm if not t['zin']]
    base = set(range(G.n))
    for t in zin:
        base &= t['core']
    if len(Z) == 1:
        return [] if len(base) == 1 else None
    for A in moving_sets(G, mov):
        inter = set(base)
        for t in A:
            inter &= t['core']
        if len(inter) == 1:
            return list(A)
    return None


def moving_sets(G, mov, limit=None):
    """All tuples A of types from mov (in list order) with Z -> prod Z/(Z cap K) bijective
    (equivalently: surjective at every stage and final intersection trivial).  DFS with pruning."""
    Z = G.center()
    nZ = len(Z)
    out = []
    ZK = [Z & t['K'] for t in mov]

    def rec(start, I, P, chosen):
        if limit is not None and len(out) >= limit:
            return
        if len(I) == 1:
            out.append(tuple(mov[i] for i in chosen))
            return
        for i in range(start, len(mov)):
            I2 = I & ZK[i]
            P2 = P * (nZ // len(ZK[i]))
            if nZ // len(I2) == P2:
                rec(i + 1, I2, P2, chosen + [i])

    rec(0, frozenset(Z), 1, [])
    return out


def try_data(G, data):
    R, act, dval = augmented_rack(G, [(t['K'], t['c']) for t in data])
    cnt = count_automorphisms(R, bound=G.n)
    return cnt, R, act, dval


def search(G, types, quandle_only, maxtries, maxpts):
    Z = G.center()
    adm = [t for t in types if t['adm'] and (t['quandle'] or not quandle_only)]
    zin = sorted([t for t in adm if t['zin']], key=lambda t: t['size'])[:25]
    mov = sorted([t for t in adm if not t['zin']], key=lambda t: t['size'])[:40]
    Alist = [()]
    if len(Z) > 1:
        Alist = moving_sets(G, mov, limit=5000)
        Alist.sort(key=lambda A: sum(t['size'] for t in A))
        Alist = Alist[:30]
    tries = 0
    candidates = []
    for nb in range(0, 4):
        for A in Alist:
            for B in itertools.combinations(zin, nb):
                data = list(A) + list(B)
                if not data:
                    continue
                tot = sum(t['size'] for t in data)
                if tot > maxpts:
                    continue
                if not faithful(G, [t['core'] for t in data]):
                    continue
                candidates.append((tot, nb, data))
    candidates.sort(key=lambda x: (x[0], x[1]))
    for tot, nb, data in candidates:
        tries += 1
        if tries > maxtries:
            return None, tries
        cnt, R, act, dval = try_data(G, data)
        if cnt == G.n:
            assert is_rack(R)
            assert rack_aut_generators_check(G, act, R)
            gen = len(G.closure(set(G.conj(g, t['c']) for t in data for g in range(G.n)))) == G.n
            return dict(data=[dict(K=sorted(t['K']), c=t['c'], size=t['size']) for t in data],
                        npts=len(R), quandle=is_quandle(R), dgen=gen, table=R), tries
    return None, tries


def main():
    maxn = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    maxtries = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    maxpts = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    minn = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    lib = load_library(32)
    results = []
    jl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'search_results.jsonl'), 'a')
    for n in range(minn, maxn + 1):
        for idx, G in enumerate(lib[n]):
            t0 = time.time()
            name = describe(G)
            rec = dict(order=n, idx=idx + 1, name=name, Z=len(G.center()), abelian=G.is_abelian())
            if G.is_abelian():
                rec['status'] = 'REALIZED (abelian, Cor. 3.2 of the source)'
                results.append(rec)
                jl.write(json.dumps(rec) + '\n'); jl.flush()
                print(n, idx + 1, name, rec['status'], flush=True)
                continue
            types = orbit_types(G)
            ex, z = thm22_excluded(G, types)
            rec['thm22'] = ex
            ns = nstar(G, types)
            rec['nstar'] = ns is not None
            nsq = nstar(G, types, quandle_only=True)
            rec['nstar_quandle'] = nsq is not None
            rec['n_types'] = len(types)
            rec['n_adm'] = sum(t['adm'] for t in types)
            if ex:
                rec['status'] = 'EXCLUDED (Theorem 2.2)'
            elif ns is None:
                rec['status'] = 'EXCLUDED (N*)'
            else:
                sol, tries = search(G, types, True, maxtries, maxpts)
                solC, info = search_C(G, types, quandle_only=True)
                rec['thmC_info_q'] = info
                if solC is None:
                    solC, info = search_C(G, types, quandle_only=False)
                    rec['thmC_info_r'] = info
                if solC is not None:
                    rec['solution_thmC'] = solC
                if sol is None or (solC is not None and solC['npts'] < sol['npts'] and solC['quandle']):
                    sol = solC
                if sol is None:
                    sol, tries2 = search(G, types, False, maxtries, maxpts)
                    tries += tries2
                rec['tries'] = tries
                if sol is None:
                    rec['status'] = 'UNDECIDED (search failed)'
                else:
                    rec['status'] = 'REALIZED (%s, %d points)' % ('quandle' if sol['quandle'] else 'rack', sol['npts'])
                    rec['solution'] = sol
            rec['time'] = round(time.time() - t0, 2)
            results.append(rec)
            jl.write(json.dumps(rec) + '\n'); jl.flush()
            print(n, idx + 1, name, '|Z|=%d' % rec['Z'], rec['status'], rec.get('time'), rec.get('thmC_info_q',''), rec.get('thmC_info_r',''), flush=True)
    jl.close()


if __name__ == '__main__':
    main()
