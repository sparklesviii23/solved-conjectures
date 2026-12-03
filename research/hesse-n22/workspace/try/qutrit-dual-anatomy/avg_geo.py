"""Part 2.2, geometry-only weights on the fixed hard sets (floating point). Output avg_geo.log / avg_geo.json."""
import json, numpy as np
from multiprocessing import Pool
from avg import *
def work(a):
    name, R = a; rng = np.random.default_rng(1); W, w, D = geo_weights(R); row = dict(name=name, w=w.tolist(), Dmin=float(D.min()), Dmax=float(D.max())); lines = ["=== %s | kappa* weights %s | D_T range %.3f..%.3f" % (name, np.round(w, 3).tolist(), D.min(), D.max())]
    for k, wt in W.items():
        ap = avg_polar(R, wt); ag, yg = avg_G1(R, wt); ac, acu, yc = avg_C(R, wt, rng)
        row[k] = dict(polar=float(ap), G1=ag, C=ac, yG1=yg.tolist(), yC=yc.tolist()); lines.append("    w = %-12s  A(polar) %+.5f | A(G1) %+.5f | A(C) %+.5f  -> %s" % (k, ap, ag, ac, "G1 passes" if ag <= 1e-7 else ("passes only with C" if ac <= 1e-7 else "FAILS even with the exact per-triple optimum")))
    return row, "\n".join(lines)
if __name__ == "__main__":
    res = []
    with Pool(7) as p:
        for row, txt in p.imap(work, sets()): print(txt, flush=True); res.append(row); json.dump(res, open("avg_geo.json", "w"))
