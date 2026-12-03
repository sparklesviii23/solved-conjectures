"""Part 3 (floating point): on the pair-plus-one set at t0, compare the rules' bases at the saddle Y with the exact tilted basis
u_3 = (0, sin a, cos a), u_{1,2} = (1, +-cos a, -+ sin a)/sqrt2, sin a = 1/sqrt12 (rotation of the polar basis about the bisector by a)."""
import numpy as np
from game import lift, loss, polar, rule_A, rule_J1, jacobi
from anatomy import cg, TAU
from avg import ub_all
t = 0.6063033229071820; c, d = np.sqrt((1 + t)/2), np.sqrt((1 - t)/2); R = np.array([[c, d, 0], [c, -d, 0], [0, 0, 1]], complex); rng = np.random.default_rng(0)
s, top, y, lib = cg(R, TAU, [np.eye(3, dtype=complex)], rng); Yh = lift(R, y); T = (0, 1, 2); Ys = Yh
# symmetrise the saddle Y is not needed: report its invariants
print("saddle Y: Y_1 eigenvalues on the complement (in-plane, e_3) = (%.6f, %.6f); Y_3 = %.6f |e_2><e_2| + %.2e |e_1><e_1|" % (np.linalg.eigvalsh(Yh[0])[2], Yh[0][2, 2].real, Yh[2][1, 1].real, Yh[2][0, 0].real))
a = np.arcsin(1/np.sqrt(12)); ex = np.array([[1, np.cos(a), -np.sin(a)], [1, -np.cos(a), np.sin(a)], [0, np.sqrt(2)*np.sin(a), np.sqrt(2)*np.cos(a)]]).T/np.sqrt(2)
def dist(U, V): return np.sqrt(max(0, 3 - sum(abs(np.vdot(U[:, k], V[:, k]))**2 for k in range(3))))
def tilt(U): return np.arcsin(min(1, abs(U[1, 2])))            # e_2 component of the third column
U0 = polar(R.T); g = 3*TAU*2*y[:, 0].sum()/3
print("tau mu_T = %.6f ; exact tilted basis: loss %.6f (payoff %+.2e), tilt %.5f rad" % (TAU, loss(ex.astype(complex), Ys), TAU - loss(ex.astype(complex), Ys), a))
for name, U in (("polar", U0), ("rule A", rule_A(R, Yh, T)), ("rule J1", rule_J1(R, Yh, T)), ("C (Jacobi converged)", jacobi(U0, Ys))):
    print("%-22s loss %.6f payoff %+.6f | tilt of u_3 toward e_2: %.5f rad | |u_3.e_3| %.5f | distance to the exact tilted basis (phase orbit not removed) %.4f" % (name, loss(U, Ys), TAU - loss(U, Ys), tilt(U), abs(U[2, 2]), dist(U, ex)))
u = ub_all(R, Yh, T, rng); print("closed-form bounds, payoff tau - UB:", {k: round(TAU - v, 6) for k, v in u.items()})
