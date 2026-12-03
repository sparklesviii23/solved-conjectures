"""Part 2 (floating point): closed-form upper bounds UB(T, Y) on min_U sum_a <u_a|Y_a|u_a>, and weighted averages over triples.
A weight w(T) >= 0 "passes" on a ray set at v = 3/4 when
      A(w, UB) := max over Y (sum tr Y = 1) of  sum_T w(T) ( UB(T, Y) - (1/12) sum_{a in T} tr Y_a )  <= 0     (w normalised to sum 1).
For geometry-only w and a UB that is a minimum of functions linear in Y (polar, G1, C), A is a concave maximisation: solved exactly
(SOCP for polar and G1; column generation for C). For Y-dependent w it is a local search.
UBs:  polar  L(U0), U0 = polar(X_T)
      G1     exact optimum of one Givens rotation from U0 in the best of the three column planes:
             min_{a<b} [ L(U0) - <u_a|Y_a|u_a> - <u_b|Y_b|u_b> + tr(W^* Y_b W) + lambda_min(W^* (Y_a - Y_b) W) ],  W = [u_a u_b]
      DESC   L(U0) - ||Om||_F^2 / (2 M),  Om = U0^* G - G^* U0,  G = [Y_a u_a],  M = (1 + sqrt2) max_a lambda_max(Y_a)
      CAY    L(U0 Cay(-t Om)),  t = ||Om||_F^2 / L''(0)  (closed-form Newton step along the geodesic, Cayley transform)
      J1     one Jacobi sweep;   C  Jacobi-converged (reference, iterative)."""
import sys, json
from itertools import combinations
import numpy as np, cvxpy as cp
from lock import perp_basis
from kappa import kappa_star
from game import feats, lift, polar, loss, jacobi, haar, rule_J1, rule_A
TAU = 1/12; S2 = np.sqrt(2)
def triples(n): return list(combinations(range(n), 3))
def detT(R, T): return abs(np.linalg.det(R[list(T)].T))**2
def geo_weights(R):
    n = len(R); w = kappa_star(R)[1]; w = np.maximum(w, 0); w = w/w.sum(); Ts = triples(n); D = np.array([detT(R, T) for T in Ts]); www = np.array([w[i]*w[j]*w[k] for i, j, k in Ts])
    out = {"1": np.ones(len(Ts)), "www": www, "D": D, "D^2": D**2, "www D": www*D, "www D^2": www*D**2, "www D^3": www*D**3, "D [D>=0.3]": D*(D >= 0.3), "D [D>=0.5]": D*(D >= 0.5)}
    return {k: v/v.sum() for k, v in out.items() if v.sum() > 0}, w, D
# ---------- closed-form UBs for a single (T, Y) ----------
def ub_all(R, Yh, T, rng=None):
    Ys = Yh[list(T)]; U = polar(R[list(T)].T); L0 = loss(U, Ys); out = {"polar": L0}
    g1 = L0
    for a, b in ((0, 1), (0, 2), (1, 2)):
        W = U[:, [a, b]]; H = W.conj().T @ (Ys[a] - Ys[b]) @ W; lm = (H[0, 0] + H[1, 1]).real/2 - np.sqrt(((H[0, 0] - H[1, 1]).real/2)**2 + abs(H[0, 1])**2)
        g1 = min(g1, L0 - (U[:, a].conj() @ Ys[a] @ U[:, a]).real - (U[:, b].conj() @ Ys[b] @ U[:, b]).real + np.trace(W.conj().T @ Ys[b] @ W).real + lm)
    out["G1"] = g1
    G = np.stack([Ys[a] @ U[:, a] for a in range(3)], axis=1); Om = U.conj().T @ G - G.conj().T @ U; g = np.linalg.norm(Om)**2
    lam = max(np.linalg.eigvalsh(Y)[-1] for Y in Ys); out["DESC"] = L0 - g/(2*(1 + S2)*lam) if lam > 1e-14 else L0
    Z = [U.conj().T @ Y @ U for Y in Ys]; d2 = sum((Om @ Om @ Z[a] - 2*Om @ Z[a] @ Om + Z[a] @ Om @ Om)[a, a].real for a in range(3))
    t = g/d2 if d2 > 1e-14 else (1/((1 + S2)*lam) if lam > 1e-14 else 0.)
    Uc = U @ np.linalg.solve(np.eye(3) + t/2*Om, np.eye(3) - t/2*Om); out["CAY"] = min(L0, loss(Uc, Ys))
    out["J1"] = loss(jacobi(U, Ys, sweeps=1), Ys)
    if rng is not None:
        out["C"] = min(loss(jacobi(U0, Ys), Ys) for U0 in [U] + [haar(rng) for _ in range(3)])
    return out
# ---------- exact concave maximisation for geometry-only weights ----------
def y_to_Y(R, y): return lift(R, y)
def avg_polar(R, w):
    n = len(R); Ts = triples(n); best = -9
    for i in range(n):
        V = perp_basis(R[i]); M = np.zeros((2, 2), complex)
        for wt, T in zip(w, Ts):
            if i in T: u = polar(R[list(T)].T)[:, T.index(i)]; c = V.conj().T @ u; M += wt*(np.outer(c, c.conj()) - TAU*np.eye(2))
        best = max(best, np.linalg.eigvalsh(M)[-1])
    return best
def g1_exprs(R, y, T):
    """cvxpy concave expressions f_p(Y), p = three planes, for triple T; y is the (n,4) variable."""
    U = polar(R[list(T)].T); F = feats(R, [U])[0]                         # F[a, i, :]
    lin = [F[a, T[a]] @ y[T[a]] for a in range(3)]; ex = []
    V = [perp_basis(R[i]) for i in T]
    def comp(W, k):                                                       # coefficients of W^* Y_{T_k} W (2x2) in y[T_k]: returns (tr/2, re01, im01, (00-11)/2) each a 4-vector
        c = V[k].conj().T @ W                                             # 2x2: columns = W vectors in V_k coords
        # Y = a I + b sx + c sy + d sz in V coords;  W^*YW = c^* (..) c
        mats = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
        Hs = [c.conj().T @ m @ c for m in mats]
        return (np.array([(h[0, 0] + h[1, 1]).real/2 for h in Hs]), np.array([h[0, 1].real for h in Hs]), np.array([h[0, 1].imag for h in Hs]), np.array([(h[0, 0] - h[1, 1]).real/2 for h in Hs]))
    for a, b in ((0, 1), (0, 2), (1, 2)):
        W = U[:, [a, b]]; ca = comp(W, a); cb = comp(W, b); o = 3 - a - b
        trb = 2*cb[0] @ y[T[b]]; mid = ca[0] @ y[T[a]] - cb[0] @ y[T[b]]
        vec = cp.hstack([ca[k] @ y[T[a]] - cb[k] @ y[T[b]] for k in (1, 2, 3)])
        ex.append(lin[o] + trb + mid - cp.norm(vec, 2))
    return ex
def avg_G1(R, w):
    n = len(R); Ts = triples(n); y = cp.Variable((n, 4)); z = cp.Variable(len(Ts)); cons = [cp.SOC(y[:, 0], y[:, 1:], axis=1), 2*cp.sum(y[:, 0]) == 1]
    for q, T in enumerate(Ts):
        if w[q] <= 0: cons.append(z[q] == 0); continue
        mu = 2*TAU*sum(y[i, 0] for i in T)
        for e in g1_exprs(R, y, T): cons.append(z[q] <= e - mu)
    pr = cp.Problem(cp.Maximize(w @ z), cons); pr.solve(solver=cp.CLARABEL)
    return float(pr.value), np.array(y.value)
def avg_C(R, w, rng, iters=60, tol=1e-8):
    n = len(R); Ts = triples(n); act = [q for q in range(len(Ts)) if w[q] > 0]; lib = {q: [polar(R[list(Ts[q])].T)] for q in act}
    for it in range(iters):
        y = cp.Variable((n, 4)); z = cp.Variable(len(Ts)); cons = [cp.SOC(y[:, 0], y[:, 1:], axis=1), 2*cp.sum(y[:, 0]) == 1]
        for q in act:
            T = Ts[q]; F = feats(R, lib[q]); mu = 2*TAU*sum(y[i, 0] for i in T)
            for b in range(len(F)): cons.append(z[q] <= sum(F[b, a, T[a]] @ y[T[a]] for a in range(3)) - mu)
        pr = cp.Problem(cp.Maximize(sum(w[q]*z[q] for q in act)), cons); pr.solve(solver=cp.CLARABEL); yv = np.array(y.value); Yh = lift(R, yv); true = 0.
        for q in act:
            T = Ts[q]; Ys = Yh[list(T)]; cand = [jacobi(U0, Ys) for U0 in [lib[q][0], lib[q][-1]] + [haar(rng) for _ in range(2)]]; U = min(cand, key=lambda U: loss(U, Ys))
            l = loss(U, Ys) - 2*TAU*sum(yv[i, 0] for i in T); true += w[q]*l
            if l < z.value[q] - tol: lib[q].append(U)
        if pr.value - true < tol: break
    return float(true), float(pr.value), yv
def sets():
    from anatomy import sets as s0
    return s0()
if __name__ == "__main__":
    rng = np.random.default_rng(1); res = []
    for name, R in sets():
        W, w, D = geo_weights(R); print("=== %s | kappa* weights %s | D_T range %.3f..%.3f" % (name, np.round(w, 3).tolist(), D.min(), D.max()), flush=True); row = dict(name=name)
        for k, wt in W.items():
            ap = avg_polar(R, wt); ag, yg = avg_G1(R, wt); ac, acu, yc = avg_C(R, wt, rng)
            row[k] = dict(polar=float(ap), G1=ag, C=ac); print("    w = %-12s  A(polar) %+.5f | A(G1) %+.5f | A(C) %+.5f  -> %s" % (k, ap, ag, ac, "passes with C" if ac <= 1e-7 else "FAILS even with exact per-triple optimum"), flush=True)
        res.append(row); json.dump(res, open("avg_geo.json", "w"))
