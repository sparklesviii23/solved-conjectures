import sys, json
sys.argv = ["x", "5", "1", "polish"]
import numpy as np
from itertools import combinations
from step2 import rays, minkappa
from lock import Lock
from kappa import kappa_star
out = json.load(open("step2_k5_polish.json")); best = max((r for r in out if "worst" in r), key=lambda r: r["worst"])
R = rays(np.array(best["x"])); np.save("worst_cone_k5.npy", R); print("worst cone: min kappa* over 5-subsets %.4f" % minkappa(R)[0])
L5 = Lock(5); L5m = []
for S in combinations(range(9), 5):
    L5.prepare(R[list(S)]); sol = L5.solve(1/12); L5m.append((sol.x[L5.ie], kappa_star(R[list(S)])[0], S))
npass = sum(m >= -1e-9 for m, _, _ in L5m); print("five-subsets passing the true lock at 3/4: %d of 126" % npass)
top = max(L5m); print("best five-subset %s: kappa* %.4f, lock value %.5f" % (top[2], top[1], L5.best(R[list(top[2])], lo=0.6, hi=1, steps=14)[0]))
print("kappa* of passing five-subsets: [%.3f, %.3f]; of failing: [%.3f, %.3f]" % (min(k for m, k, _ in L5m if m >= -1e-9), max(k for m, k, _ in L5m if m >= -1e-9), min([k for m, k, _ in L5m if m < -1e-9] or [np.nan]), max([k for m, k, _ in L5m if m < -1e-9 and np.isfinite(k)] or [np.nan])))
print("full nine-label lock value: %.5f" % Lock(9).best(R, lo=0.6, hi=1, steps=14)[0])
h1 = json.load(open("step1_k5_star_long.json")); bad = min((r for r in h1 if r["v"] is not None), key=lambda r: r["v"])
print("Half 1 failing five-ray set: kappa* %.4f, lock value %.5f" % (bad["kstar"], bad["v"]))
