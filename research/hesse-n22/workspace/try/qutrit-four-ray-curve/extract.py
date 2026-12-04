"""FLOAT: extraction test of the (minD, kappa*) four-ray rule against the empirical failure staircase.

A quartet F with invariants (d, k) is DOMINATED if some failing four-ray set F' found by curve.py (or stored in
the bridge outputs) has minD(F') >= d and kappa*(F') <= k.  Every monotone rule "lock F if kappa* <= K(minD)"
that admits F also admits F', which fails.  A geometry is OBSTRUCTED if all its quartets are dominated.
Margin of a quartet = min over failing F' with minD(F') >= d of kappa*(F') - k   (+inf if none).
Usage: python extract.py CURVE.jsonl OUT.json
"""
import json, os, sys
from itertools import combinations
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BR = os.path.join(HERE, "..", "qutrit-four-ray-bridge")
sys.path.insert(0, BR); sys.path.insert(0, HERE)
import bridge as B  # noqa: E402
from curve import mind, failing_seeds, DELTAS  # noqa: E402

FAIL = None


def staircase(curve_file):
    pts = []
    for l in open(curve_file):
        for f in json.loads(l)["front"]:
            pts.append((f["minD"], f["kappa"]))
    for d, R in failing_seeds():
        pts.append((d, B.kappa_star(R)))
    pts.sort(key=lambda t: (-t[0], t[1]))
    front, best = [], np.inf
    for d, k in pts:
        if k < best - 1e-12:
            best = k; front.append((d, k))
    return front           # minD decreasing, kappa decreasing


def K_of(delta, front):
    ks = [k for d, k in front if d >= delta]
    return min(ks) if ks else np.inf


def geom(t):
    name, R = t
    R = B.normalize(R); rows = []
    for F in combinations(range(len(R)), 4):
        Q = R[list(F)]; d = mind(Q); k = B.kappa_star(Q)
        rows.append((F, d, k, K_of(d, FAIL) - k))
    best = max(rows, key=lambda r: r[3])
    return dict(name=name, n=len(R), kappa=B.kappa_star(R), obstructed=bool(best[3] <= 0),
                best_quartet=list(best[0]), best_minD=best[1], best_kappa=best[2], margin=best[3],
                quartets=[[list(F), d, k, m] for F, d, k, m in rows])


def geometries():
    arc = B.load_archive(os.path.join(BR, ".."))
    arc["two-trine-0.2+e0"] = B.two_trine(0.2, [1, 0, 0]); arc["hesse9"] = B.hesse()
    for l in open(os.path.join(BR, "out", "q1.jsonl")):
        r = json.loads(l); arc["q1-%s-%d" % (r["family"], r["idx"])] = np.array(r["rays"][0]) + 1j * np.array(r["rays"][1])
    return arc


if __name__ == "__main__":
    FAIL = staircase(sys.argv[1])
    print("staircase points:", len(FAIL))
    for d in DELTAS:
        print("  K^(%.3f) = %.5f" % (d, K_of(d, FAIL)))
    arc = geometries()
    with Pool(int(os.environ.get("WORKERS", os.cpu_count()))) as p:
        res = p.map(geom, list(arc.items()))
    obs = [r for r in res if r["obstructed"]]
    fin = [r["margin"] for r in res if np.isfinite(r["margin"])]
    print("geometries", len(res), "obstructed", len(obs), "worst finite margin", min(fin) if fin else None)
    for r in sorted(res, key=lambda r: r["margin"])[:12]:
        print("  %-36s n=%d k*=%.4f best quartet %s minD=%.4f kappa=%.4f margin=%+.5f" % (
            r["name"], r["n"], r["kappa"], r["best_quartet"], r["best_minD"], r["best_kappa"], r["margin"]))
    json.dump(dict(staircase=FAIL, results=res), open(sys.argv[2], "w"))
