"""Sample sup |D1(p,q)| over pairs in the Heisenberg unit ball, incl. near-diagonal and near-cut pairs:
bounded => identity map has distortion O(eps^2) to first order (supports d_GH = O(eps^2))."""
import numpy as np
import heis1 as H
import perturb as P
rng = np.random.default_rng(0)
Yf = {"su2": P.make_Yfun(*P.su2_pert()), "a": P.make_Yfun(*P.gamma2_pert(1, 0, 0)), "b": P.make_Yfun(*P.gamma2_pert(0, 1, 0))}


def ball_pt():
    while True:
        v = rng.uniform(-1, 1, 3) * np.array([1, 1, 0.08])
        if H.dist(np.zeros(3), v) <= 1:
            return v


for name, f in Yf.items():
    m = {"generic": 0, "near-diagonal": 0, "near-cut": 0}
    for _ in range(600):
        p = ball_pt(); q = ball_pt()
        m["generic"] = max(m["generic"], abs(H.D1(p, q, f, 200)))
        d = rng.normal(size=3) * np.array([1, 1, 0.1]) * 10 ** rng.uniform(-4, -1)
        m["near-diagonal"] = max(m["near-diagonal"], abs(H.D1(p, p + d, f, 200)))
        w = np.array([1e-6 * rng.normal(), 1e-6 * rng.normal(), rng.uniform(-0.08, 0.08)])
        m["near-cut"] = max(m["near-cut"], abs(H.D1(p, H.mul(p, w), f, 400)))
    print(name, {k: round(v, 5) for k, v in m.items()})
