"""Atlas scan (floating point): every stride-th atlas frame as a Parseval frame directly (w_i = c_i, no subsets). argv: stride, procs, kinds (comma list; EX allowed)."""
import sys, json
import numpy as np
from multiprocessing import Pool
from pg import *
from atlas_frames import atlas
KINDS = sys.argv[3].split(",")
def one(a):
    fid, zone, Y, v = a; c = np.linalg.norm(Y, axis=1)**2; R = Y/np.sqrt(c)[:, None]; rng = np.random.default_rng(abs(hash(fid)) % 2**31); out = dict(fid=fid, zone=zone, n=len(c), v_true=v)
    for k in KINDS: out[k] = r_exact(c, R, rng)[0] if k == "EX" else r_value(c, R, k)[0]
    return out
if __name__ == "__main__":
    stride = int(sys.argv[1]); jobs = [(fid, zone, Y, v) for i, (fid, zone, Y, v, d) in enumerate(atlas()) if i % stride == 0]
    with Pool(int(sys.argv[2])) as p: rows = p.map(one, jobs, chunksize=4)
    json.dump(rows, open("atlas_scan_%s.json" % "_".join(k.replace("+", "p") for k in KINDS), "w"))
    for k in KINDS:
        r = np.array([x[k] for x in rows]); ok = r == r; w = int(np.nanargmax(r)); zs = {}
        for x in rows:
            if x[k] > 1/12 + 1e-9: zs[x["zone"]] = zs.get(x["zone"], 0) + 1
        print("%-3s: %d frames (stride %d, %d solver errors) | fails at 3/4: %d %s | worst r %.6f rho %+.4f v_crit %.5f (%s, %s, v_true %.5f) | median v_crit %.5f | frames with v_crit < v_true - 1e-6: %d ; v_crit > v_true + 1e-4: %d" % (k, len(rows), stride, (~ok).sum(), (r[ok] > 1/12 + 1e-9).sum(), zs, r[w], 12*r[w] - 1, 1 - 3*r[w], rows[w]["fid"], rows[w]["zone"], rows[w]["v_true"], 1 - 3*np.nanmedian(r), sum(1 - 3*x[k] < x["v_true"] - 1e-6 for x in rows if x[k] == x[k]), sum(1 - 3*x[k] > x["v_true"] + 1e-4 for x in rows if x[k] == x[k])))
