"""Independent re-check of the lowest 56-basis minimiser: solve the leakage program at fixed v with two solvers and print statuses."""
import json, numpy as np, cvxpy as cp
from lib56 import bases56, conf
from kappa import kappa_star
r = min(json.load(open("lib56_adv_2.0.json")), key=lambda r: r["v"]); R = conf(np.array(r["x"])); bases = bases56(R)
n = 7; Q = np.array(bases).transpose(0, 2, 1).reshape(-1, 3); m = len(Q); nb = len(bases)
a11 = np.zeros((n, m)); a22 = a11.copy(); re = a11.copy(); im = a11.copy()
for i in range(n):
    q, _ = np.linalg.qr(np.c_[R[i], np.eye(3)]); c = Q @ q[:, 1:].conj()
    a11[i] = abs(c[:, 0])**2; a22[i] = abs(c[:, 1])**2; z = c[:, 0]*c[:, 1].conj(); re[i] = z.real; im[i] = z.imag
print("kappa* %.5f, bases %d, weights %s" % (kappa_star(R)[0], nb, np.round(kappa_star(R)[1]/kappa_star(R)[1].sum()*3, 3)))
# direct optimisation: minimise tau (bilinear in tau*t) is not convex, so test feasibility at fixed v
for v in (0.70, 0.71, 0.715, 0.72, 0.73, 0.75):
    tau = (1 - v)/3; x = cp.Variable((m, n), nonneg=True); p = cp.Variable(nb, nonneg=True); s = cp.Variable()
    cons = [cp.sum(p) == 1, cp.sum(x, axis=1) == np.kron(np.eye(nb), np.ones((3, 1))) @ p]
    for i in range(n):
        xi = x[:, i]; t = cp.sum(xi); d1 = tau*t - a11[i] @ xi + s; d2 = tau*t - a22[i] @ xi + s
        cons.append(cp.SOC(d1 + d2, cp.hstack([2*(re[i] @ xi), 2*(im[i] @ xi), d1 - d2])))
    out = []
    for solver in (cp.CLARABEL, cp.SCS):
        pr = cp.Problem(cp.Minimize(s), cons); pr.solve(solver=solver, **({"eps": 1e-7, "max_iters": 200000} if solver == cp.SCS else {}))
        out.append("%s: %s, min slack needed %.2e" % (solver, pr.status, pr.value))
    print("v = %.3f | " % v + " | ".join(out), "(feasible iff slack <= 0)")
