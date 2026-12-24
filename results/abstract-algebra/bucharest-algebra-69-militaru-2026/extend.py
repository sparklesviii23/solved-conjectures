"""Extension of the search beyond order 32 (evidence only).
Usage: python -I extend.py ORDER [ORDER ...]
Builds the solvable groups of each order (cyclic extensions, cached in
smallgroups_extra.json), then runs the same tests/search as search.py and
appends records to extend_results.jsonl.  Groups without a normal subgroup of
prime index (for |G| <= 63 only A5) are not produced.
"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import groups
from groups import Group, load_library, groups_of_order
from search import orbit_types, thm22_excluded, nstar, search
from thmc import search_C
from names import describe

here = os.path.dirname(os.path.abspath(__file__))
cache = os.path.join(here, 'smallgroups_extra.json')
lib = load_library(32)
for n, gs in lib.items():
    groups._LIB[n] = gs
extra = json.load(open(cache)) if os.path.exists(cache) else {}
for k, v in extra.items():
    groups._LIB[int(k)] = [Group(t) for t in v]

out = open(os.path.join(here, 'extend_results.jsonl'), 'a')
for n in map(int, sys.argv[1:]):
    t0 = time.time()
    gs = groups_of_order(n)
    for d in sorted(groups._LIB):
        if d > 32 and str(d) not in extra:
            extra[str(d)] = [G.T for G in groups._LIB[d]]
    json.dump(extra, open(cache, 'w'))
    print('order', n, 'groups built', len(gs), round(time.time() - t0, 1), flush=True)
    for idx, G in enumerate(gs):
        t1 = time.time()
        rec = dict(order=n, idx=idx + 1, Z=len(G.center()), abelian=G.is_abelian())
        if G.is_abelian():
            rec['status'] = 'REALIZED (abelian)'
            out.write(json.dumps(rec) + '\n'); out.flush()
            continue
        rec['name'] = describe(G)
        types = orbit_types(G)
        ex, z = thm22_excluded(G, types)
        ns = nstar(G, types)
        if ex:
            rec['status'] = 'EXCLUDED (Theorem 2.2)'
        elif ns is None:
            rec['status'] = 'EXCLUDED (N*)'
        else:
            sol, info = search_C(G, types, quandle_only=True)
            rec['thmC_info'] = info
            if sol is None:
                sol, tries = search(G, types, True, 150, 300)
            if sol is None:
                sol, info2 = search_C(G, types, quandle_only=False)
                rec['thmC_info_r'] = info2
            if sol is None:
                sol, tries = search(G, types, False, 150, 300)
            if sol is None:
                rec['status'] = 'UNDECIDED'
            else:
                rec['status'] = 'REALIZED (%s, %d points)' % ('quandle' if sol['quandle'] else 'rack', sol['npts'])
                rec['solution'] = {k: v for k, v in sol.items()}
        rec['time'] = round(time.time() - t1, 1)
        out.write(json.dumps(rec) + '\n'); out.flush()
        print(n, idx + 1, rec.get('name'), '|Z|=%d' % rec['Z'], rec['status'], rec['time'],
              rec.get('thmC_info', ''), flush=True)
