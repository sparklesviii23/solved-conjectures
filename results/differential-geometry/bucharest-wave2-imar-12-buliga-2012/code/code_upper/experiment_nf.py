"""Theorem A check on the truncated normal form with chi != 0 (not covered by SU(2)/SL(2)).
sup over a fixed pair set in K of |d_eps - dhat| / eps^2 for eps = 0.4 .. 0.05."""
import json
import numpy as np
from normalform import NormalForm
from srdist import heis_dist, heis_mul

rng = np.random.default_rng(2024)


def sample_ball(n, R=1.0):
    pts = []
    while len(pts) < n:
        q = rng.uniform([-R, -R, -R**2 / (4 * np.pi)], [R, R, R**2 / (4 * np.pi)])
        if heis_dist(np.zeros(3), q) <= R:
            pts.append(q)
    return pts


pts = sample_ball(24)
pairs = [(pts[i], pts[i + 1]) for i in range(0, 12, 2)]
pairs += [(np.zeros(3), q) for q in pts[12:16]]
for p in pts[16:22]:
    pairs.append((p, heis_mul(p, np.array([1e-7, 0, rng.uniform(0.005, 0.04)]))))
pairs.append((np.zeros(3), np.array([1e-9, 0, 0.06])))

CASES = {"chi only (a,b,c)=(1,0,-1): kappa=0, chi=4": (1, 0, -1),
         "kappa only (1,0,1): kappa=4, chi=0": (1, 0, 1),
         "mixed (1,0.5,0): kappa=2, chi=2.236": (1, 0.5, 0)}
out = {}
for name, (a, b, c) in CASES.items():
    rows = []
    for eps in (0.4, 0.2, 0.1, 0.05):
        N = NormalForm(a, b, c, eps)
        worst, fails = 0.0, 0
        for p, q in pairs:
            d = N.dist(p, q)
            if d is None:
                fails += 1
                continue
            worst = max(worst, abs(d - heis_dist(p, q)))
        rows.append(dict(eps=eps, sup=worst, over_eps2=worst / eps**2, fails=fails))
        print(f"{name}: eps={eps:5.3f} sup|d_eps-dhat|={worst:.3e}  /eps^2={worst/eps**2:.4f}  /eps={worst/eps:.4f}  newton-fails={fails}/{len(pairs)}", flush=True)
    out[name] = rows
json.dump(out, open("results_nf.json", "w"), indent=1)
