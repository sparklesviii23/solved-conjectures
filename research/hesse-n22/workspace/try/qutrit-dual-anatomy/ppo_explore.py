"""Part 3 exploration (floating point): saddle of the dual game for (psi_1, psi_2, e_3), |<psi_1,psi_2>| = t."""
import sys, numpy as np
from game import primal, lift
from anatomy import cg, master, TAU
from lock import perp_basis
np.set_printoptions(precision=6, suppress=True, linewidth=200)
t = float(sys.argv[1]); v = float(sys.argv[2]); tau = (1 - v)/3; s_ = np.sqrt(1 - t*t)
# symmetric coordinates: bisector m = e1, antibisector = e2
c, d = np.sqrt((1 + t)/2), np.sqrt((1 - t)/2)
R = np.array([[c, d, 0], [c, -d, 0], [0, 0, 1]], complex); rng = np.random.default_rng(0)
s, top, y, lib = cg(R, tau, [np.eye(3, dtype=complex)], rng)
print("t %.6f v %.4f: game value %+.3e, gap %.1e, %d bases" % (t, v, s, top - s, len(lib)))
Yh = lift(R, y)
for i in range(3): print("Y_%d =\n" % (i+1), Yh[i].real, "\n imag max", abs(Yh[i].imag).max(), " eig", np.linalg.eigvalsh(Yh[i]))
e, p, x = primal(R, lib, tau); act = [b for b in range(len(lib)) if p[b] > 1e-6]
print("primal eps %.3e, active bases %d" % (e, len(act)))
for b in sorted(act, key=lambda b: -p[b]):
    U = lib[b]; lab = x[b].argmax(axis=1); print("p %.5f labels %s purity %s\n|U|^2 cols=basis vectors:\n" % (p[b], lab.tolist(), np.round(x[b].max(axis=1)/p[b], 3).tolist()), U.T.round(5))
print("---- active bases: p, labels, |U^T| rows flattened")
for b in sorted(act, key=lambda b: -p[b]):
    print("%.5f %s %s" % (p[b], x[b].argmax(axis=1).tolist(), np.round(abs(lib[b].T).ravel(), 4).tolist()))
