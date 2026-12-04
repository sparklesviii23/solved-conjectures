"""FLOAT builder of the exact certificates checked by verify_bridge.py (needs numpy, cvxpy, clarabel).
Usage:  python build_certs.py out/q2.jsonl KAPPA  [OUT=bridge_certificates.json]
Picks the lowest-eps4 four-ray record found by Stage 1 Q2 at chart bound KAPPA, rounds it into Q(w),
and builds: Hesse kappa* duals for all 126 four-subsets, a conditioning witness and separating costs.
Floating point only proposes; every inequality is re-checked exactly by verify_bridge.py.
"""
import json, sys, os
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement
import numpy as np
import cvxpy as cp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_bridge as V  # noqa: E402
import bridge as B         # noqa: E402
from lock import perp_basis  # noqa: E402

S3 = np.sqrt(3.0)


def to_qw(z, den=10**9):
    z = complex(z); b = 2 * z.imag / S3; a = z.real + b / 2
    return [str(Fr(a).limit_denominator(den)), str(Fr(b).limit_denominator(den))]


def qw_c(x):
    a, b = float(Fr(x[0])), float(Fr(x[1])); return complex(a - b / 2, b * S3 / 2)


def mat_c(M): return np.array([[qw_c(e) for e in r] for r in M])
def vec_c(v): return np.array([qw_c(e) for e in v])


def herm(M): return (M + M.H) / 2


def factor(M, den):
    lam, U = np.linalg.eigh((M + M.conj().T) / 2)
    return [[to_qw(c, den) for c in np.sqrt(l) * U[:, k]] for k, l in enumerate(lam) if l > 1e-11]


def hesse_part(claim="74641/20000"):
    H = [vec_c(q) for q in V.hesse_rays()]
    recs = []
    for F in combinations(range(9), 4):
        X = cp.Variable((3, 3), hermitian=True); Y = cp.Variable((3, 3), hermitian=True)
        cons = [X >> 0, Y >> 0, cp.real(cp.trace(Y)) == 1]
        for i in F:
            q = H[i]; Pq = np.outer(q, q.conj())
            cons.append(cp.real(cp.trace(Pq @ X)) <= cp.real(cp.trace(Pq @ Y)))
        p = cp.Problem(cp.Maximize(cp.real(cp.trace(X))), cons); p.solve(solver=cp.CLARABEL)
        recs.append(dict(F=list(F), x=factor(X.value, 10**9), y=factor(Y.value, 10**9), float=p.value))
    print("hesse float min kappa dual", min(r["float"] for r in recs))
    for r in recs: r.pop("float")
    return dict(claim=claim, subsets=recs)


def sep_costs(R):
    n = len(R); Vs = [perp_basis(r) for r in R]
    Z = [cp.Variable((2, 2), hermitian=True) for _ in range(n)]
    Y = [Vs[i] @ Z[i] @ Vs[i].conj().T for i in range(n)]
    s = [cp.real(cp.trace(Z[i])) for i in range(n)]
    d = cp.Variable(); cons = [z >> 0 for z in Z] + [sum(s) == 1]
    Hs, Es = {}, {}
    for m in combinations_with_replacement(range(n), 3):
        Hm = cp.Variable((3, 3), hermitian=True); e = cp.Variable(3)
        for a in range(3):
            cons.append(herm(Y[m[a]] - Hm - e[a] * np.eye(3)) >> 0)
        cons.append(cp.real(cp.trace(Hm)) + cp.sum(e) - sum(s[l] for l in m) / 12 >= d)
        Hs[m], Es[m] = Hm, e
    p = cp.Problem(cp.Maximize(d), cons); p.solve(solver=cp.CLARABEL)
    Yv = [Vs[i] @ Z[i].value @ Vs[i].conj().T for i in range(n)]
    return p.value, Yv, {m: Hs[m].value for m in Hs}, {m: Es[m].value for m in Es}


def fail_part(R0, den_ray=10**6):
    rays_q = [[to_qw(c, den_ray) for c in r] for r in R0]
    Rf = np.array([vec_c(q) for q in rays_q]); Rf = Rf / np.linalg.norm(Rf, axis=1, keepdims=True)
    k, w = B.kappa_star(Rf, return_w=True)
    wq = [Fr(float(x)).limit_denominator(10**6) for x in np.maximum(w, 0)]
    rays_e = [V.vec(q) for q in rays_q]
    S = V.frame(rays_e, wq); Sf = mat_c([[ [str(e[0]), str(e[1])] for e in r] for r in S])
    lam = np.linalg.eigvalsh(Sf)
    lo = Fr(lam[0] * (1 - 1e-7)).limit_denominator(10**12); hi = Fr(lam[-1] * (1 + 1e-7)).limit_denominator(10**12)
    assert V.pos_def(V.msub(S, V.eye(lo))) and V.pos_def(V.msub(V.eye(hi), S))
    kclaim = Fr(int(np.ceil(float(hi / lo) * 1000)), 1000)
    d, Yv, Hv, Ev = sep_costs(Rf)
    print(f"F0 float kappa*={k:.6f}  exact witness {float(hi/lo):.6f}  claim {kclaim}  separation d={d:.6e}")
    assert d > 0, "lock does not fail at the rounded rays"
    G = []
    for qe, Yi in zip(rays_e, Yv):
        n2 = float(V.real(V.inner(qe, qe)))   # exact K = (q^*q)(I - P): divide by (q^*q)^2
        G.append(factor(Yi / n2 ** 2, 10**9))
    # exact Y
    Ye, se = [], []
    for q, gens in zip(rays_e, G):
        K = V.msub(V.eye(V.real(V.inner(q, q))), V.outer(q)); Zm = V.zero()
        for g in gens: Zm = V.madd(Zm, V.outer(V.vec(g)))
        Yi = V.mmul(V.mmul(K, Zm), K); Ye.append(Yi); se.append(V.tr(Yi))
    Yef = [mat_c([[[str(e[0]), str(e[1])] for e in r] for r in Yi]) for Yi in Ye]
    mult = []; bump = Fr(0)
    for m in combinations_with_replacement(range(4), 3):
        Hf = (Hv[m] + Hv[m].conj().T) / 2
        Hq = [[None] * 3 for _ in range(3)]
        for i in range(3):
            Hq[i][i] = [str(Fr(Hf[i, i].real).limit_denominator(10**9)), "0"]
            for j in range(i + 1, 3):
                Hq[i][j] = to_qw(Hf[i, j]); x = V.cj(V.num(Hq[i][j])); Hq[j][i] = [str(x[0]), str(x[1])]
        He = [[V.num(e) for e in r] for r in Hq]; Hcf = mat_c(Hq)
        eta = []
        for a in range(3):
            lm = np.linalg.eigvalsh(Yef[m[a]] - Hcf)[0]; marg = 1e-9 * max(1.0, abs(lm))
            while True:
                e = Fr(lm - marg).limit_denominator(10**12)
                if V.pos_def(V.msub(V.msub(Ye[m[a]], He), V.eye(e))): break
                marg *= 10
            eta.append(e)
            bump = max(bump, V.real(V.sub(V.sub(Ye[m[a]][0][0], He[0][0]), (e, Fr(0)))) + 1)
        gap = V.tr(He) + sum(eta) - Fr(1, 12) * sum(se[l] for l in m)
        assert gap > 0, (m, float(gap))
        mult.append(dict(labels=list(m), H=Hq, eta=[str(e) for e in eta]))
    return dict(rays=rays_q, w=[str(x) for x in wq], lo=str(lo), hi=str(hi), kappa_claim=str(kclaim),
                G=G, multisets=mult, bump=str(bump), float_kappa=k, float_sep=d)


if __name__ == "__main__":
    src, kap = sys.argv[1], float(sys.argv[2]); out = sys.argv[3] if len(sys.argv) > 3 else "bridge_certificates.json"
    recs = [json.loads(l) for l in open(src)]
    recs = [r for r in recs if abs(r["kappa"] - kap) < 1e-6]
    best = min(recs, key=lambda r: r["value"])
    print("selected Q2 record idx", best["idx"], "seed", best["seed"], "eps4", best["value"])
    R0 = np.array(best["rays"][0]) + 1j * np.array(best["rays"][1])
    C = dict(hesse=hesse_part(), fail4=fail_part(R0), source=dict(file=src, kappa=kap, idx=best["idx"], eps4=best["value"]))
    json.dump(C, open(out, "w"))
    print("wrote", out)
