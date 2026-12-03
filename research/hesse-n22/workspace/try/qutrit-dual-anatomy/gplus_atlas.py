"""Atlas scan (floating point) for w = www D (or argv weight) with the closed-form bound G1+.
Every stride-th atlas frame; every seven-subset whose inherited-weight frame operator has condition number <= 2.
argv: weight, stride, procs."""
import sys, json
import numpy as np
from multiprocessing import Pool
from gate import weight
from gplus import A_plus
from atlas_frames import atlas, subsets7
def one(a):
    fid, zone, Y, key = a; R9 = Y/np.linalg.norm(Y, axis=1)[:, None]; out = []
    for kap, keep in subsets7(Y):
        try: ks, wt, live = weight(R9[keep], key); v = A_plus(R9[keep], wt, live, rel=True)[0]
        except Exception: ks = v = float("nan")
        out.append((fid, zone, keep, float(kap), float(ks), float(v)))
    return out
if __name__ == "__main__":
    key = sys.argv[1]; stride = int(sys.argv[2]); jobs = [(fid, zone, Y, key) for i, (fid, zone, Y, v, d) in enumerate(atlas()) if i % stride == 0]; rows = []
    with Pool(int(sys.argv[3])) as p:
        for k, out in enumerate(p.imap_unordered(one, jobs, chunksize=4)):
            rows += out
            if k % 50 == 49: print("  %d frames, %d subsets, fails %d, worst %+.5f" % (k + 1, len(rows), sum(r[5] > 1e-7 for r in rows), max(r[5] for r in rows if r[5] == r[5])), flush=True)
    ok = [r for r in rows if r[5] == r[5]]; bad = [r for r in ok if r[5] > 1e-7]; zc = {}
    for r in bad: zc[r[1]] = zc.get(r[1], 0) + 1
    print("w = %s, G1+, scale-free margin rho: %d frames (stride %d), %d seven-subsets with inherited kappa <= 2, %d solver errors | fails on %d | worst value %+.5f | median %+.5f | failures by zone %s" % (key, len(jobs), stride, len(rows), len(rows) - len(ok), len(bad), max(r[5] for r in ok), float(np.median([r[5] for r in ok])), zc))
    json.dump(dict(key=key, n=len(rows), worst=sorted(ok, key=lambda r: -r[5])[:100]), open("gplus_atlas_rel_%s.json" % key.replace(" ", "_").replace("^", ""), "w"))
