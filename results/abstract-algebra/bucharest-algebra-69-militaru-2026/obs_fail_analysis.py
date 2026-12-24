"""For the groups of order <= 32 that fail the criterion: test whether the
hypothesis of Theorem 2.2 (some z in Z\\1 lies in H for every admissible type)
and of Corollary 2.3 (z in every non-central cyclic subgroup) hold, and print
invariants (|Z|, Z structure, exponent, #involutions, |G'|, class sizes)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *
from obs_groups import library
from collections import Counter
rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "obs_small_results.json")))
fails = {(r["order"], r["idx"]) for r in rows if not r["rack"]}
for (n, k, G) in library(32):
    if (n, k) not in fails:
        continue
    TD = TypeData(G)
    Z = TD.Z
    adm_noZ = [t for t in range(len(TD.types)) if TD.admissible[t] and not TD.Zin[t]]
    inter = set(Z)
    for t in adm_noZ:
        inter &= TD.subs[TD.types[t][0]]
    thm22 = len(inter) > 1
    noncentral = [g for g in range(G.n) if g not in Z]
    c23 = set(Z) - {G.e}
    for g in noncentral:
        c23 &= G.closure([g])
    ords = Counter(G.order(a) for a in Z)
    inv = sum(1 for a in range(G.n) if G.order(a) == 2)
    exp = max(G.order(a) for a in range(G.n))
    der = G.closure([G.m(G.m(a, b), G.m(G.inv[a], G.inv[b])) for a in range(G.n) for b in range(G.n)])
    ZH = sorted(set(len(Z & TD.subs[TD.types[t][0]]) for t in adm_noZ))
    print(n, k, "|Z|=%d Zorders=%s exp=%d inv=%d |G'|=%d" % (len(Z), dict(ords), exp, inv, len(der)),
          "Thm2.2:", thm22, "Cor2.3:", bool(c23), "adm types with Z not in H:", len(adm_noZ), "|Z cap H| values:", ZH)
