"""Cyclic-intersection obstruction (obstruction.md, Corollary 6):
M = { <g> cap Z(G) : g not central }.  If no family K_1..K_r of subgroups of Z,
each containing a member of M, makes Z -> prod Z/K_i bijective, then G is not
Aut of a rack.  Test it on all non-abelian groups of order <= 32 and compare with
the full criterion (obs_small_results.json)."""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *
from obs_groups import library

def cyclic_obstruction(G):
    Z = G.center()
    M = set(G.closure([g]) & Z for g in range(G.n) if g not in Z)
    subsZ = [K for K in G.subgroups() if K <= Z]
    allowed = [K for K in subsZ if any(m <= K for m in M) and K != Z]
    # bijectivity: prod |Z:K_i| = |Z| and intersection trivial
    z = len(Z)
    if z == 1:
        return False
    for r in range(1, 6):
        for Ks in itertools.combinations_with_replacement(allowed, r):
            p = 1
            for K in Ks: p *= z // len(K)
            if p != z: continue
            inter = set(Z)
            for K in Ks: inter &= K
            if len(inter) == 1:
                return False  # not obstructed
    return True

if __name__ == '__main__':
    rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "obs_small_results.json")))
    verdict = {(r["order"], r["idx"]): r["rack"] for r in rows}
    for (n, k, G) in library(32):
        if G.is_abelian(): continue
        ob = cyclic_obstruction(G)
        if ob or not verdict[(n, k)]:
            print(n, k, "criterion:", "rack" if verdict[(n, k)] else "NO", " cyclic-intersection obstruction:", ob)
        assert not (ob and verdict[(n, k)])
