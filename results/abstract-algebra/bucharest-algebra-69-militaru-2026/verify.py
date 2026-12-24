"""Independent re-check of every realization in search_results.jsonl.
For each REALIZED nonabelian group: rebuild X from the stored data (K, c),
check the rack axioms, that G acts faithfully by automorphisms, recount |Aut X|
(exact, no bound up to 10*|G|), and, when the classes of the c's generate G,
check the hypotheses of Theorem C directly in Aut(G) (Stab = Inn), which is
independent of the rack automorphism counter.
Usage: python -I verify.py
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import load_library, automorphisms
from rack import augmented_rack, is_rack, is_quandle, count_automorphisms, rack_aut_generators_check
from thmc import type_key

lib = load_library(32)
here = os.path.dirname(os.path.abspath(__file__))
recs = [json.loads(l) for l in open(os.path.join(here, 'search_results.jsonl'))]
ok = bad = 0
jobs = []
for r in recs:
    for key in ('solution', 'solution_thmC'):
        if key in r and not (key == 'solution_thmC' and r[key]['table'] == r['solution']['table']):
            jobs.append((r, key))
for r, key in jobs:
    G = lib[r['order']][r['idx'] - 1]
    data = [(frozenset(d['K']), d['c']) for d in r[key]['data']]
    R, act, dval = augmented_rack(G, data)
    assert R == r[key]['table']
    assert is_rack(R)
    assert rack_aut_generators_check(G, act, R)
    faithful = len({tuple(act[g]) for g in range(G.n)}) == G.n
    cnt = count_automorphisms(R, bound=10 * G.n)
    Z = G.center()
    # Theorem C hypotheses
    keys = [type_key(G, K, c) for K, c in data]
    distinct = len(set(keys)) == len(keys)
    adm = all((G.normalizer(K) & G.centralizer([c])) <= G.closure(K | Z) for K, c in data)
    inter = set(Z); prod = 1
    for K, c in data:
        inter &= (Z & K); prod *= len(Z) // len(Z & K)
    bij = (len(inter) == 1) and (prod == len(Z))
    els = set()
    for K, c in data:
        els |= {G.conj(g, c) for g in range(G.n)}
    gen = len(G.closure(els)) == G.n
    thmc = None
    if gen and distinct and adm and bij and faithful:
        S = set(keys)
        st = sum(1 for th in automorphisms(G)
                 if {type_key(G, [th[x] for x in K], th[c]) for K, c in data} == S)
        thmc = (st == G.n // len(Z))
    good = faithful and cnt == G.n and (thmc in (None, True))
    ok += good; bad += (not good)
    r.setdefault('cert', {})[key] = dict(pts=len(R), quandle=is_quandle(R), count=cnt, thmC=thmc, ok=good)
    print(r['order'], r['idx'], r['name'], key, 'pts', len(R), 'quandle', is_quandle(R), 'count', cnt,
          'thmC-certificate', thmc, 'OK' if good else 'FAIL', flush=True)
print('verified', ok, 'failed', bad)
json.dump([dict(order=r['order'], idx=r['idx'], cert=r.get('cert')) for r in recs], open(os.path.join(here, 'verify_results.json'), 'w'))
