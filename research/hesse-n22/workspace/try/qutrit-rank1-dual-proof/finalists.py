"""FLOAT (CPU): re-solve GPU finalists with the exact-structure rank-1 lock SDP.
eps(tau) = min_s F_tau(s) (game value).  Reports pinch lambda_max (re-optimised over w), eps at 1/15 and 1/12,
and the rank-1 visibility.  Usage: python finalists.py OUT.json GPU1.json [GPU2.json ...]"""
import json, sys
import numpy as np
from rank1 import Rank1Lock, pinch

rows = []
for fn in sys.argv[2:]:
    d = json.load(open(fn))
    for r in d["finalists"][:12]:
        R = np.array(r["v"][0]) + 1j * np.array(r["v"][1])
        L = Rank1Lock(len(R)); lm, w = pinch(R)
        row = dict(src=fn, n=len(R), gpuF=r["F"], gpu_tau=d["tau"], pinch=lm, eps15=L.eps(R, 1 / 15),
                   eps12=L.eps(R, 1 / 12), vis=L.vis(R), v=r["v"], s=r["s"])
        rows.append(row)
        print("%s n=%d gpuF=%+.6f pinch=%.6f eps(1/15)=%+.6f eps(1/12)=%+.6f vis=%.6f" % (
            fn, row["n"], row["gpuF"], lm, row["eps15"], row["eps12"], row["vis"]), flush=True)
json.dump(rows, open(sys.argv[1], "w"))
G = 1 / (908 - 384 * 3 ** 0.5)
ok = [r for r in rows if r["pinch"] <= 0.8 + 1e-7]
print("pinch-feasible:", len(ok), " min eps(1/12) = %+.7f (G* = %.7f)" % (min(r["eps12"] for r in ok), G),
      " min vis = %.6f" % min(r["vis"] for r in ok))
