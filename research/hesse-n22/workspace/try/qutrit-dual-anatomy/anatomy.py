"""Part 1 (floating point): anatomy of the worst-case dual adversary {Y_i} on hard seven-ray sets, at v = 3/4 (tau = 1/12).
For each set: column generation to gap (best response - library value) < 1e-10 with Clarabel at tight tolerances,
the final master re-solved with SCS, then per-ray mu_i = tr Y_i, eigenvalues on the complement of psi_i, bias ratio,
alignment of the top eigenvector, and the game restricted to isotropic Y_i = (mu_i/2) K_i.
Output: anatomy.json (R, y, stats) and a printed report."""
import sys, json
from itertools import combinations
import numpy as np, cvxpy as cp
from lock import hesse, perp_basis
from kappa import kappa_star
from lib56 import bases56
import game
from game import feats, lift, oracle, polar
TAU = 1/12
TIGHT = dict(tol_gap_abs=1e-13, tol_gap_rel=1e-13, tol_feas=1e-13, max_iter=500)
def master(R, bases, tau, iso=False, solver="CLARABEL"):
    n = len(R); F = feats(R, bases); nb = len(F); y = cp.Variable((n, 4)); m = cp.Variable((nb, 3)); s = cp.Variable()
    cons = [cp.SOC(y[:, 0], y[:, 1:], axis=1), 2*cp.sum(y[:, 0]) == 1, cp.sum(m, axis=1) <= s]
    if iso: cons.append(y[:, 1:] == 0)
    for i in range(n):
        Fi = F[:, :, i, :].reshape(nb*3, 4); cons.append(cp.reshape(m, (nb*3,), order="C") >= 2*tau*y[i, 0] - Fi @ y[i])
    pr = cp.Problem(cp.Minimize(s), cons)
    if solver == "CLARABEL": pr.solve(solver=cp.CLARABEL, **TIGHT)
    else: pr.solve(solver=cp.SCS, eps=1e-11, max_iters=400000)
    return float(s.value), np.array(y.value)
def cg(R, tau, bases, rng, iso=False, iters=200, tol=1e-10, add=40):
    bases = list(bases)
    for it in range(iters):
        s, y = master(R, bases, tau, iso); cand = oracle(R, y, tau, rng, starts=6); top = cand[0][0]
        if top <= s + tol: break
        bases += [U for pay, U, T in cand[:add] if pay > s + tol]
    return s, top, y, bases
def sets():
    H = hesse(); out = [("Hesse 7-subset", H[:7])]
    def rows(f, pick):
        for r in pick(json.load(open(f))):
            x = np.array(r["x"]); k = len(x)//6; R = (x[:3*k] + 1j*x[3*k:]).reshape(k, 3); yield r, R/np.linalg.norm(R, axis=1)[:, None]
    for r, R in rows("../qutrit-dstar-and-k7/lib56_adv_2.0.json", lambda d: sorted(d, key=lambda r: r["v"])[:4]): out.append(("lib56 failing set %.5f" % r["v"], R))
    for r, R in rows("../qutrit-dual-game-k7/kill_k7_2.0_lock.json", lambda d: [r for r in d if "Hesse" not in r["name"]]): out.append(("kill-test: " + r["name"] + " (v %.5f)" % r["v"], R))
    return out
def anatomy(R, y, w):
    n = len(R); Yh = lift(R, y); rows = []
    for i in range(n):
        mu = 2*y[i, 0]; r = np.linalg.norm(y[i, 1:]); l1, l2 = y[i, 0] + r, y[i, 0] - r; beta = r/y[i, 0] if y[i, 0] > 1e-9 else float("nan")
        row = dict(mu=float(mu), w=float(w[i]), l1=float(l1), l2=float(l2), beta=float(beta))
        if mu > 1e-7 and beta > 1e-4:
            ev, E = np.linalg.eigh(Yh[i]); top = E[:, -1]; al = []
            for j in range(n):
                if j == i: continue
                pj = R[j] - R[i]*np.vdot(R[i], R[j]); nj = np.linalg.norm(pj); al.append((float(abs(np.vdot(top, pj))**2/nj**2) if nj > 1e-9 else 0., j))
            row["top_align"] = sorted(al, reverse=True)[:3]
            # polar error directions: for triples containing i, the component of the polar column of i orthogonal to psi_i
            pe = []
            for T in combinations(range(n), 3):
                if i not in T: continue
                u = polar(R[list(T)].T)[:, T.index(i)]; e = u - R[i]*np.vdot(R[i], u); ne = np.linalg.norm(e)
                if ne > 1e-9: pe.append((float(abs(np.vdot(top, e))**2/ne**2), T))
            row["top_polar_err"] = sorted(pe, reverse=True)[:2]; row["mean_polar_err_align"] = float(np.mean([p[0] for p in pe])) if pe else None
        rows.append(row)
    return rows
if __name__ == "__main__":
    rng = np.random.default_rng(5); res = []
    for name, R in sets():
        ks, w = kappa_star(R); w = w/w.sum()*1.0
        s, top, y, lib = cg(R, TAU, bases56(R), rng); s2, y2 = master(R, lib, TAU, solver="SCS")
        si, topi, yi, libi = cg(R, TAU, bases56(R), rng, iso=True)
        print("=== %s | kappa* %.4f | game value at 3/4: %+.10f (best response %+.10f, gap %.1e) | SCS on final library %+.8f, max |dY| %.1e | %d bases" % (name, ks, s, top, top - s, s2, abs(y - y2).max(), len(lib)))
        print("    isotropic adversary: %+.10f (gap %.1e); bias gains the adversary %.6f; isotropic mu = %s" % (si, topi - si, si - s, np.round(2*yi[:, 0], 4).tolist()), flush=True)
        an = anatomy(R, y, w)
        for i, r in enumerate(an):
            line = "    ray %d: mu %.5f | kappa* weight (normalised) %.5f | eig (%.6f, %.6f) | beta %.4f" % (i, r["mu"], r["w"], r["l1"], r["l2"], r["beta"])
            if "top_align"in r: line += " | top eigvec vs projected rays: " + ", ".join("%d:%.3f" % (j, a) for a, j in r["top_align"]) + " | vs polar error dirs: best %.3f mean %.3f" % (r["top_polar_err"][0][0], r["mean_polar_err_align"])
            print(line)
        G = abs(R.conj() @ R.T)**2
        res.append(dict(name=name, kstar=float(ks), game=float(s), top=float(top), scs=float(s2), iso=float(si), R_re=R.real.tolist(), R_im=R.imag.tolist(), y=y.tolist(), y_iso=yi.tolist(), w=w.tolist(), rays=an, gram=G.tolist()))
        json.dump(res, open("anatomy.json", "w"))
