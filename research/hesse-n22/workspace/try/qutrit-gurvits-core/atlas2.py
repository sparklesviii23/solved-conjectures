"""1-in-STRIDE sample of atlas_10k (nine-ray Parseval frames used directly) for the given kinds (floating point). argv: stride, procs, kinds..."""
import sys, json
import numpy as np
from multiprocessing import Pool
from core import *
from atlas_frames import atlas
def f(a):
    fid, zone, Y, vt, kinds = a; c = np.linalg.norm(Y, axis=1)**2; R = Y/np.sqrt(c)[:, None]; out = {}
    for k in kinds:
        try: out[k] = rv(c, R, k)
        except Exception: out[k] = float("nan")
    return fid, zone, vt, out
if __name__ == "__main__":
    st = int(sys.argv[1]); kinds = sys.argv[3:]; jobs = [(fid, zone, Y, vt, kinds) for q, (fid, zone, Y, vt, dm) in enumerate(atlas()) if q % st == 0]
    with Pool(int(sys.argv[2])) as p: res = p.map(f, jobs, chunksize=4)
    json.dump([(a, b, c, d) for a, b, c, d in res], open("atlas2.json", "w"))
    for k in kinds:
        v = np.array([d[k] for _, _, _, d in res]); j = int(np.nanargmax(v)); bad = [res[i][1] for i in range(len(v)) if v[i] > 1/12 + 1e-9]
        print("%-8s %d frames (stride %d, %d solver errors) | fails 3/4: %d %s | worst r %.6f v_crit %.5f (%s, %s, v_true %.5f) | median v_crit %.5f" % (k, len(v), st, int(np.sum(v != v)), len(bad), dict((z, bad.count(z)) for z in set(bad)), v[j], 1 - 3*v[j], res[j][0], res[j][1], res[j][2], 1 - 3*np.nanmedian(v)), flush=True)
