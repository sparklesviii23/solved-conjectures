"""FLOAT: does each archived admissible geometry contain a quartet with kappa*(F) <= 2+sqrt3 and min_T D_T(F) >= 3/8 ?"""
import json, sys, numpy as np, bridge as B
from itertools import combinations
from multiprocessing import Pool
K = 2 + 3 ** 0.5
def mind(R): return min(abs(np.linalg.det(R[list(T)].T)) ** 2 for T in combinations(range(4), 3))
def ev(t):
    name, R = t; R = B.normalize(R); best = None
    for F in combinations(range(len(R)), 4):
        Q = R[list(F)]; d = mind(Q)
        if d >= 0.375 - 1e-9:
            k = B.kappa_star(Q)
            if k <= K + 1e-9:
                return name, True, F, d, k
        best = d if best is None else max(best, d)
    return name, False, None, best, None
if __name__ == "__main__":
    arc = B.load_archive(".."); arc["two-trine-0.2+e0"] = B.two_trine(0.2, [1, 0, 0]); arc["hesse9"] = B.hesse()
    for l in open("out/q1.jsonl"):
        r = json.loads(l); arc["q1-%s-%d" % (r["family"], r["idx"])] = np.array(r["rays"][0]) + 1j * np.array(r["rays"][1])
    with Pool(8) as p: res = p.map(ev, list(arc.items()))
    bad = [r for r in res if not r[1]]
    print("geometries", len(res), "with a C* quartet", len(res) - len(bad), "without", len(bad))
    for r in bad[:15]: print("  NO C*:", r[0], "max minD over quartets %.4f" % r[3])
