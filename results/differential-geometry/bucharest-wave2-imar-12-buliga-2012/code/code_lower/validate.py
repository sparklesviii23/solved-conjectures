"""Validation of heis1 (closed form) against an independent PMP shooting solver."""
import numpy as np
import sympy as sp
import heis1 as H
import perturb as P

rng = np.random.default_rng(1)


def rand_pt(R=0.5):
    return rng.uniform(-R, R, 3) * np.array([1, 1, 0.3])


# 1. Heisenberg distance & gradient check
sh0 = P.Shooter(P.X1, P.X2)
errs, gerrs = [], []
for _ in range(6):
    p, q = rand_pt(), rand_pt()
    L, phi, c = H.geod_params(H.mul(H.inv(p), q))
    gp, gq = H.grads(p, q)
    P0 = -gp * L  # covector at p for time-1 parametrisation
    Ls, _, res = sh0.dist(p, q, P0)
    errs.append(abs(Ls - L))
    h = 1e-6
    fd = np.array([(H.dist(p, q + h * e) - H.dist(p, q - h * e)) / (2 * h) for e in np.eye(3)])
    fdp = np.array([(H.dist(p + h * e, q) - H.dist(p - h * e, q)) / (2 * h) for e in np.eye(3)])
    gerrs.append(max(np.max(np.abs(fd - gq)), np.max(np.abs(fdp - gp))))
print("Heisenberg: max |L_shoot - L_closed| =", max(errs), " max grad err =", max(gerrs))

# 2. SU(2) first-order field vs exact series
s = sp.Symbol("s")
E1, E2 = P.su2_exact_fields(s, order=10)
Y1, Y2 = P.su2_pert()
d1 = sp.simplify(sp.diff(E1, s).subs(s, 0) - Y1)
d2 = sp.simplify(sp.diff(E2, s).subs(s, 0) - Y2)
d0 = sp.simplify(E1.subs(s, 0) - P.X1), sp.simplify(E2.subs(s, 0) - P.X2)
print("SU2 s^0 term == Heisenberg:", d0, " s^1 term matches su2_pert:", d1.T, d2.T)
print("SU2 Y1 =", Y1.T, " Y2 =", Y2.T)

# 3. D1 vs central finite difference of shooting distances
tests = {"su2": P.su2_pert(), "gamma_a": P.gamma2_pert(1, 0, 0), "gamma_b": P.gamma2_pert(0, 1, 0)}
for name, (Ya, Yb) in tests.items():
    Yfun = P.make_Yfun(Ya, Yb)
    for _ in range(3):
        p, q = rand_pt(), rand_pt()
        L, phi, c = H.geod_params(H.mul(H.inv(p), q))
        gp, _ = H.grads(p, q)
        hs = 1e-4
        vals = []
        for sg in (+1, -1):
            sh = P.Shooter(P.X1 + sg * hs * Ya, P.X2 + sg * hs * Yb)
            Ls, _, res = sh.dist(p, q, -gp * L)
            vals.append(Ls)
        fd = (vals[0] - vals[1]) / (2 * hs)
        an = H.D1(p, q, Yfun)
        print(f"{name}: D1 formula {an:+.10f}  FD shooting {fd:+.10f}  diff {abs(an-fd):.1e}")
