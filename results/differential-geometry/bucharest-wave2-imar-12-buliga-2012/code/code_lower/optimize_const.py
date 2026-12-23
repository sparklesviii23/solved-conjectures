"""Search for six-point configurations maximising the lower-bound constant |ell_C(Y)|
for Y = SU(2) jet (kappa direction) and Y = traceless gamma2 (chi direction).
Points are kept in the Heisenberg ball of radius RMAX < 1 (so they lie in B_s for small s)."""
import json
import sys
import numpy as np
from scipy.optimize import minimize
import heis1 as H
import perturb as P

RMAX = 0.97
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 3)
which = sys.argv[1] if len(sys.argv) > 1 else "su2"
# normal form g = a x^2 + 2bxy + c y^2:  kappa = 6(a+c), chi = 2 sqrt((a-c)^2 + 4 b^2)  (invariants_num.py)
# "su2": kappa=1, chi=0.  "chiamp": rotation-optimised chi amplitude per unit chi: |(ell_c - ell_a, ell_b)|/4
Y = {"su2": P.su2_pert(), "chi": P.gamma2_pert(-1, 0, 1), "kap": P.gamma2_pert(1, 0, 1)}.get(which, P.su2_pert())
Yf = P.make_Yfun(*Y)
Yu = P.make_Yfun(*P.gamma2_pert(-1, 0, 1))  # (u=1, b=0): chi = 4
Yb = P.make_Yfun(*P.gamma2_pert(0, 1, 0))   # (u=0, b=1): chi = 4


def pt(v):
    """map R^3 -> open Heisenberg ball of radius RMAX via dilation of a direction"""
    w = np.array([v[0], v[1], v[2]])
    r0 = H.dist(np.zeros(3), w) if np.linalg.norm(w) > 0 else 1.0
    rad = RMAX / (1 + np.exp(-np.linalg.norm(v[3:4]) if len(v) > 3 else 0))
    return w


def config(theta):
    pts = [np.zeros(3)]
    for k in range(5):
        a, b, cz, t = theta[4 * k:4 * k + 4]
        w = np.array([a, b, cz])
        d = H.dist(np.zeros(3), w)
        lam = RMAX / (1 + np.exp(-t)) / d  # target radius in (0, RMAX)
        pts.append(np.array([lam * w[0], lam * w[1], lam**2 * w[2]]))
    return pts


def ell(C):
    J = H.jacobian(C)
    n, S, _ = H.cokernel(J)
    nn = 2 * np.sum(np.abs(n))
    if which == "chiamp":
        lu = n @ H.D1_vector(C, Yu, 80) / nn
        lb = n @ H.D1_vector(C, Yb, 80) / nn
        return np.hypot(lu, lb) / 4, S[-2] / S[0], H.regularity(C)
    return n @ H.D1_vector(C, Yf, 80) / nn, S[-2] / S[0], H.regularity(C)


def obj(theta):
    try:
        C = config(theta)
        v, sv, reg = ell(C)
    except Exception:
        return 1.0
    if reg < 0.02 or sv < 1e-4:
        return 1.0
    return -abs(v)


best = None
for trial in range(int(sys.argv[3]) if len(sys.argv) > 3 else 40):
    th0 = np.concatenate([np.concatenate([rng.normal(size=2), rng.normal(size=1) * 0.1, [rng.uniform(0, 4)]]) for _ in range(5)])
    f0 = obj(th0)
    if f0 >= 0:
        continue
    res = minimize(obj, th0, method="Powell", options={"maxfev": 3000, "xtol": 1e-6, "ftol": 1e-10})
    if best is None or res.fun < best[0]:
        best = (res.fun, res.x)
        C = config(res.x)
        v, sv, reg = ell(C)
        print(f"trial {trial}: |ell| = {abs(v):.6e}  sv_ratio {sv:.2e}  regularity {reg:.3f}  radii {[round(H.dist(np.zeros(3), p), 3) for p in C[1:]]}", flush=True)
C = config(best[1])
v, sv, reg = ell(C)
out = {"Y": which, "ell": float(v), "sv_ratio": float(sv), "regularity": float(reg), "config": [p.tolist() for p in C]}
json.dump(out, open(f"best_config_{which}.json", "w"), indent=1)
print(json.dumps(out))
