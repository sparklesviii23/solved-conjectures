"""Six-point obstruction: lower bound for d_GH(P(eps), P(0)) at order eps^2.

For a configuration C = (o=0, p1..p5) in the Heisenberg ball, the 15 mutual distances
Delta(C) depend on 15 coordinates; Delta is invariant under the rotation about the z-axis,
so rank J <= 14 and the cokernel n (n^T J = 0) is generically 1-dimensional.
For F = X + s Y the functional  ell_C(Y) = n . D1_Y(C) / (2 |n|_1)  is (Theorem in
analysis_lower.md)  a lower bound:  liminf_{s->0} d_GH(B_s, B_0)/s >= |ell_C(Y)|.
It vanishes on gauge directions (coordinate changes + frame rotations).
"""
import json
import sys
import numpy as np
import heis1 as H
import perturb as P

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
NQ = 120


def rand_config(R=0.55, k=6):
    pts = [np.zeros(3)]
    while len(pts) < k:
        v = rng.uniform(-1, 1, 3) * np.array([R, R, R**2 / 2])
        if H.dist(np.zeros(3), v) < 0.9:
            pts.append(v)
    return pts


def analyse(C, Yfuns):
    J = H.jacobian(C, fix_first=True)
    n, S, Vt = H.cokernel(J)
    out = {"sv_small": S[-2:].tolist(), "sv_ratio": float(S[-2] / S[0])}
    # kernel of J should be the rotation generator (-y, x, 0) at each free point
    rot = np.concatenate([[-p[1], p[0], 0.0] for p in C[1:]])
    rot /= np.linalg.norm(rot)
    out["ker_is_rotation"] = float(abs(Vt[-1] @ rot))
    vals = {}
    for name, Yf in Yfuns.items():
        vals[name] = float(n @ H.D1_vector(C, Yf, NQ) / (2 * np.sum(np.abs(n))))
    out["ell"] = vals
    return out, n


def main():
    gauge = [P.make_Yfun(*g) for g in P.gauge_basis()]
    Yf = {"su2": P.make_Yfun(*P.su2_pert()),
          "a": P.make_Yfun(*P.gamma2_pert(1, 0, 0)),
          "b": P.make_Yfun(*P.gamma2_pert(0, 1, 0)),
          "c": P.make_Yfun(*P.gamma2_pert(0, 0, 1))}
    full = [P.make_Yfun(*f) for f in P.full_basis()]
    rows, rows_full, report = [], [], []
    for trial in range(8):
        C = rand_config()
        reg = H.regularity(C)
        if reg < 0.05:
            continue
        res, n = analyse(C, Yf)
        g = [n @ H.D1_vector(C, gf, NQ) / (2 * np.sum(np.abs(n))) for gf in gauge]
        res["max_gauge"] = float(np.max(np.abs(g)))
        res["regularity"] = float(reg)
        res["config"] = [p.tolist() for p in C]
        rows.append([res["ell"][k] for k in ("a", "b", "c")])
        rows_full.append([n @ H.D1_vector(C, ff, NQ) / (2 * np.sum(np.abs(n))) for ff in full])
        report.append(res)
        print(json.dumps({k: res[k] for k in ("sv_small", "ker_is_rotation", "max_gauge", "ell")}))
    A = np.array(rows)
    print("singular values of [ell_C(a), ell_C(b), ell_C(c)] over configs:", np.linalg.svd(A, compute_uv=False))
    F = np.array(rows_full)
    print("singular values of ell_C on full 28-dim weight-1 space:", np.linalg.svd(F, compute_uv=False))
    # SU(2) class in terms of normal-form (a,b,c): least squares
    su = np.array([r["ell"]["su2"] for r in report])
    coef, *_ = np.linalg.lstsq(A, su, rcond=None)
    print("su2 class ~ (a,b,c) =", coef, " residual", np.max(np.abs(A @ coef - su)))
    json.dump(report, open("lower_bound_report.json", "w"), indent=1)


if __name__ == "__main__":
    main()
