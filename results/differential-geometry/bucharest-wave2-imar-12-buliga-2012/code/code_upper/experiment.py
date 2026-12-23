"""Numerical evidence for Theorem A: sup_{p,q in K} |d_eps(p,q) - dhat(p,q)| = Theta(eps^2)
in R^1-free privileged coordinates (exponential coordinates of SO(3) and SL(2,R)),
Theta(eps) in coordinates with a weight-0 term, and the naive same-control endpoint error ~ eps.

Output: table to stdout and results_upper.json.
"""
import json
import sys
import numpy as np
from srdist import LieSR, heis_dist, heis_mul, heis_inv, heis_geod_params, heis_endpoint

rng = np.random.default_rng(12345)


def sample_ball(n, R=1.0):
    pts = []
    while len(pts) < n:
        q = rng.uniform([-R, -R, -R**2 / (4 * np.pi)], [R, R, R**2 / (4 * np.pi)])
        if heis_dist(np.zeros(3), q) <= R:
            pts.append(q)
    return pts


# pair set: random pairs in the unit ball, pairs from the origin, near-vertical pairs
pts = sample_ball(40)
pairs = []
for i in range(0, 40, 2):
    pairs.append(("random", pts[i], pts[i + 1]))
for q in pts[:10]:
    pairs.append(("origin", np.zeros(3), q))
for p in pts[10:20]:
    t = rng.uniform(0.005, 0.04)
    q = heis_mul(p, np.array([1e-7, 0, t]))
    pairs.append(("vertical", p, q))
for t in (0.02, 0.05, 0.0795):
    pairs.append(("vertical0", np.zeros(3), np.array([1e-9, 0.0, t])))
# short pairs at scale ~ eps^2 handled separately below

EPS = [0.4, 0.2, 0.1, 0.05, 0.025]


def bad(xi, eps):
    """weight-0 gauge: bad coordinates xi_bad with true point = Psi_eps(xi) = (x + eps z, y, z)"""
    return np.array([xi[0] + eps * xi[2], xi[1], xi[2]])


def run(s):
    G = LieSR(s)
    rows = []
    for eps in EPS:
        errs = {"random": 0, "origin": 0, "vertical": 0, "vertical0": 0}
        bad_err = 0.0
        naive = 0.0
        for kind, p, q in pairs:
            dh = heis_dist(p, q)
            de, _ = G.dist_rescaled(p, q, eps)
            errs[kind] = max(errs[kind], abs(de - dh))
            if kind in ("random", "vertical"):
                db, _ = G.dist_rescaled(bad(p, eps), bad(q, eps), eps)
                if np.isfinite(db):
                    bad_err = max(bad_err, abs(db - dh))
                else:
                    print("  (bad-coords Newton failure skipped)", flush=True)
            if kind in ("vertical", "vertical0", "random"):
                # naive: apply the Heisenberg-minimising control to the curved frame, measure
                # dhat(endpoint, target) (the same-control endpoint defect)
                ph, c, L = heis_geod_params(heis_mul(heis_inv(p), q))
                g_end = G.point(p, eps) @ G.endpoint(ph, c if abs(c) > 1e-12 else 1e-12, L, eps)
                xi_end = G.log_rescaled(g_end, eps)
                naive = max(naive, heis_dist(xi_end, q))
        tot = max(errs.values())
        rows.append(dict(eps=eps, sup_err=tot, sup_err_over_eps2=tot / eps**2, by_kind=errs,
                         bad_coords_err=bad_err, bad_over_eps=bad_err / eps,
                         naive_endpoint_defect=naive, naive_over_eps=naive / eps))
        print(f"s={s:+d} eps={eps:6.3f} sup|d_eps-dhat|={tot:.3e} /eps^2={tot/eps**2:8.4f} | "
              + " ".join(f"{k}:{v/eps**2:7.4f}" for k, v in errs.items())
              + f" | bad-coords err/eps={bad_err/eps:7.4f} | naive endpoint dhat/eps={naive/eps:7.4f}", flush=True)
    return rows


def short_pairs(s):
    """pairs at distance comparable to eps^2 .. eps: error stays O(eps^2) uniformly in r"""
    G = LieSR(s)
    out = []
    for eps in (0.2, 0.1, 0.05):
        worst = 0
        for r in (eps**2, eps, 0.3):
            for _ in range(6):
                p = sample_ball(1, 0.8)[0]
                v = rng.normal(size=3)
                v[2] *= 0.3
                v = v / heis_dist(np.zeros(3), v) * r if heis_dist(np.zeros(3), v) > 0 else v
                # scale v by Heisenberg dilation to distance r
                d0 = heis_dist(np.zeros(3), v)
                lam = r / d0
                v = np.array([lam * v[0], lam * v[1], lam**2 * v[2]])
                q = heis_mul(p, v)
                de, _ = G.dist_rescaled(p, q, eps)
                dh = heis_dist(p, q)
                worst = max(worst, abs(de - dh))
        out.append(dict(eps=eps, worst=worst, over_eps2=worst / eps**2))
        print(f"s={s:+d} short pairs eps={eps}: worst |d_eps-dhat|/eps^2 = {worst/eps**2:.4f}", flush=True)
    return out


def min_check(s, n=6, eps=0.1):
    """minimality spot-check: Newton from a grid of turning angles; report whether any
    converged geodesic is shorter than the one returned"""
    G = LieSR(s)
    worst = 0.0
    for kind, p, q in pairs[:n] + pairs[-6:]:
        d, _ = G.dist_rescaled(p, q, eps)
        g = np.linalg.solve(G.point(p, eps), G.point(q, eps))
        target = G.log_rescaled(g, eps)
        ph0, c0, L0 = heis_geod_params(target)
        for c in np.linspace(-6.2, 6.2, 13):
            for dph in (0, 1.5, 3.0, 4.5):
                sol = G._newton(np.array([ph0 + dph, c, L0]), target, eps)
                if sol is not None:
                    worst = max(worst, d - sol[2])
    print(f"s={s:+d} minimality check eps={eps}: max(returned - other solution) = {worst:.2e} (<=0 means returned is minimal)")
    return worst


if __name__ == '__main__':
    res = {}
    for s in (1, -1):
        res[f"s={s}"] = dict(table=run(s), short=short_pairs(s), min_check=min_check(s))
    with open("results_upper.json", "w") as f:
        json.dump(res, f, indent=1, default=float)
