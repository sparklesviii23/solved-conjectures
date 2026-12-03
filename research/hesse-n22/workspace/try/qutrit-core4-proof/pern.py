"""Track 1 table: worst r per n on the 195-frame pool for the best rule of each family (floating point)."""
import sys
import numpy as np
from multiprocessing import Pool
from core import *
from joint2 import pool_frames
P = pool_frames()
def f(a):
    k, i = a
    try: return rv(P[i][1], P[i][2], k)
    except Exception: return float("nan")
if __name__ == "__main__":
    kinds = sys.argv[2:]
    with Pool(int(sys.argv[1])) as p: V = np.array(p.map(f, [(k, i) for k in kinds for i in range(len(P))])).reshape(len(kinds), len(P))
    ns = np.array([len(c) for _, c, _ in P])
    for k, v in zip(kinds, V): print("%-10s fails %3d of %d | worst v_crit per n: %s" % (k, int(np.sum(v > 1/12 + 1e-9)), len(P), "  ".join("n=%d: %.5f" % (n, 1 - 3*np.nanmax(v[ns == n])) for n in range(4, 10))), flush=True)
