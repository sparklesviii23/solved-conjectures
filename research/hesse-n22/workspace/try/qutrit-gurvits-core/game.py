"""The minimax dual game for the k-label lock (floating point).
Player: a labelled orthonormal basis (U, labels). Adversary: Y_i >= 0 on the orthogonal complement of psi_i, sum tr Y_i = 1.
payoff(U, labels; Y) = sum_a ( tau tr Y_{l_a} - <u_a| Y_{l_a} |u_a> ),  tau = (1 - v)/3.
The set passes at v iff  min_Y max_{U, labels} payoff >= 0.
master(R, bases, tau): adversary's best Y against a finite list of bases (labels free)        -> (s, Y)
primal(R, bases, tau): the same value from the player's side, with mixture weights and labels  -> (eps, p, x)
oracle(R, Y, tau):     best responses: Jacobi-converged bases for the distinct label triples, closed form for repeated labels
rules A, B, B+, J1:    closed-form Y-adapted bases for a triple (see functions)."""
from itertools import combinations
import numpy as np, cvxpy as cp
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
from lock import perp_basis
def polar(X): u, _, w = np.linalg.svd(X); return u @ w
def feats(R, bases):
    """F[b, a, i, :] with <u|Yhat_i|u> = F . (a_i, b_i, c_i, d_i),  Y_i = [[a+d, b-ic],[b+ic, a-d]] in the basis V_i."""
    n = len(R); V = [perp_basis(r) for r in R]; Bs = np.array(bases); F = np.zeros((len(Bs), 3, n, 4))
    for i in range(n):
        c = np.einsum("ji,bja->bai", V[i].conj(), Bs)            # c[b, a, :] = V_i^dagger u_a
        z = c[..., 0].conj()*c[..., 1]; p0 = abs(c[..., 0])**2; p1 = abs(c[..., 1])**2
        F[:, :, i, 0] = p0 + p1; F[:, :, i, 1] = 2*z.real; F[:, :, i, 2] = 2*z.imag; F[:, :, i, 3] = p0 - p1
    return F
def lift(R, y):
    out = []
    for r, (a, b, c, d) in zip(R, y):
        V = perp_basis(r); out.append(V @ np.array([[a + d, b - 1j*c], [b + 1j*c, a - d]]) @ V.conj().T)
    return np.array(out)
def master(R, bases, tau):
    n = len(R); F = feats(R, bases); nb = len(F); y = cp.Variable((n, 4)); m = cp.Variable((nb, 3)); s = cp.Variable()
    cons = [cp.SOC(y[:, 0], y[:, 1:], axis=1), 2*cp.sum(y[:, 0]) == 1, cp.sum(m, axis=1) <= s]
    Fm = F.reshape(nb*3, n*4); yv = cp.reshape(y, (n*4,), order="C")
    for i in range(n):
        Fi = F[:, :, i, :].reshape(nb*3, 4); cons.append(cp.reshape(m, (nb*3,), order="C") >= 2*tau*y[i, 0] - Fi @ y[i])
    pr = cp.Problem(cp.Minimize(s), cons); pr.solve(solver=cp.CLARABEL)
    return float(s.value), np.array(y.value)
def primal(R, bases, tau):
    n = len(R); F = feats(R, bases); nb = len(F); x = cp.Variable((nb*3, n), nonneg=True); p = cp.Variable(nb, nonneg=True); e = cp.Variable()
    cons = [cp.sum(p) == 1, cp.sum(x, axis=1) == np.kron(np.eye(nb), np.ones((3, 1))) @ p]
    for i in range(n):
        Fi = F[:, :, i, :].reshape(nb*3, 4); xi = x[:, i]; t = cp.sum(xi)
        cons.append(cp.SOC(2*tau*t - Fi[:, 0] @ xi - 2*e, cp.hstack([Fi[:, 1] @ xi, Fi[:, 2] @ xi, Fi[:, 3] @ xi])))
    pr = cp.Problem(cp.Maximize(e), cons); pr.solve(solver=cp.CLARABEL)
    return float(e.value), np.array(p.value), np.array(x.value).reshape(nb, 3, n)
def value(R, bases, steps=16, lo=0.3, hi=1.0):
    for _ in range(steps):
        v = (lo + hi)/2
        if primal(R, bases, (1 - v)/3)[0] >= -1e-9: lo = v
        else: hi = v
    return lo
def loss(U, Ys): return sum((U[:, a].conj() @ Ys[a] @ U[:, a]).real for a in range(3))
def jacobi(U, Ys, sweeps=200):
    U = U.copy(); last = loss(U, Ys)
    for _ in range(sweeps):
        for p, q in ((0, 1), (0, 2), (1, 2)):
            W = U[:, [p, q]]; w, E = np.linalg.eigh(W.conj().T @ (Ys[p] - Ys[q]) @ W); U[:, p] = W @ E[:, 0]; U[:, q] = W @ E[:, 1]
        cur = loss(U, Ys)
        if last - cur < 1e-14: break
        last = cur
    return U
def haar(rng): q, r = np.linalg.qr(rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))); return q*(np.diag(r)/abs(np.diag(r)))
def best_triple(R, Yh, T, rng, starts=4):
    """Rule C: min over U(3) of sum_a <u_a|Y_{T_a}|u_a> (Jacobi from the polar basis and random starts)."""
    Ys = Yh[list(T)]; best = None
    for U0 in [polar(R[list(T)].T)] + [haar(rng) for _ in range(starts)]:
        U = jacobi(U0, Ys); l = loss(U, Ys)
        if best is None or l < best[0]: best = (l, U)
    return best
def oracle(R, y, tau, rng, starts=4):
    n = len(R); Yh = lift(R, y); g = 2*tau*y[:, 0]; out = []
    for T in combinations(range(n), 3):
        l, U = best_triple(R, Yh, T, rng, starts); out.append((g[list(T)].sum() - l, U, T))
    for i in range(n):
        for j in range(n):
            if i == j: continue
            w, E = np.linalg.eigh(Yh[j] - Yh[i]); u = E[:, 0]; q, _ = np.linalg.qr(np.c_[u, np.eye(3)])
            out.append((2*g[i] + g[j] - 2*y[i, 0] - w[0], np.c_[q[:, 1], q[:, 2], u], (i, i, j)))
    return sorted(out, key=lambda t: -t[0])
def cg(R, tau, bases, rng, iters=80, tol=1e-7, add=25, log=False):
    bases = list(bases)
    for it in range(iters):
        s, y = master(R, bases, tau); cand = oracle(R, y, tau, rng); top = cand[0][0]
        if log: print("   cg %2d: bases %3d, library value %+.6f, best response %+.6f" % (it, len(bases), s, top), flush=True)
        if top <= s + tol: break
        bases += [U for pay, U, T in cand[:add] if pay > s + tol]
    return s, top, y, bases
# ---------------- closed-form Y-adapted rules for a triple T (labels T_a on column a) ----------------
def rule_A(R, Yh, T):
    """One geodesic step from the polar basis along minus the Riemannian gradient, with exact line search."""
    Ys = Yh[list(T)]; U = polar(R[list(T)].T); G = np.stack([Ys[a] @ U[:, a] for a in range(3)], axis=1); Om = U.conj().T @ G - G.conj().T @ U
    nm = np.linalg.norm(Om)
    if nm < 1e-14: return U
    r = minimize_scalar(lambda t: loss(U @ expm(-t*Om), Ys), bounds=(0, 4/nm), method="bounded", options={"xatol": 1e-10})
    return U @ expm(-r.x*Om) if r.fun < loss(U, Ys) else U
def rule_B(R, Yh, T, plus=False):
    """Anchored: u_0 = psi_i, (u_1, u_2) the eigenbasis of the compression of Y_j - Y_k to the complement. Best of the three anchors.
    plus=True: then one exact two-plane step mixing u_0 with u_1 or with u_2 (the better one)."""
    best = None
    for s in range(3):
        i, j, k = T[s], T[(s+1) % 3], T[(s+2) % 3]; V = perp_basis(R[i]); w, E = np.linalg.eigh(V.conj().T @ (Yh[j] - Yh[k]) @ V)
        U = np.c_[R[i]/np.linalg.norm(R[i]), V @ E[:, 0], V @ E[:, 1]]; Ys = Yh[[i, j, k]]; cands = [U]
        if plus:
            for q in (1, 2):
                U2 = U.copy(); W = U[:, [0, q]]; w2, E2 = np.linalg.eigh(W.conj().T @ (Ys[0] - Ys[q]) @ W); U2[:, 0] = W @ E2[:, 0]; U2[:, q] = W @ E2[:, 1]; cands.append(U2)
        for Uc in cands:
            l = loss(Uc, Ys)
            if best is None or l < best[0]: best = (l, Uc, (i, j, k))
    return best
def rule_J1(R, Yh, T):
    """Polar basis followed by one Jacobi sweep (three exact two-plane steps)."""
    return jacobi(polar(R[list(T)].T), Yh[list(T)], sweeps=1)
def rule_payoffs(R, y, tau, rng=None):
    """max over the distinct triples of the payoff of each rule against Y; also the bases used."""
    n = len(R); Yh = lift(R, y); g = 2*tau*y[:, 0]; res = {k: (-9., None) for k in ("polar", "A", "B", "B+", "J1", "C")}
    rng = rng or np.random.default_rng(0)
    def upd(k, pay, U):
        if pay > res[k][0]: res[k] = (pay, U)
    for T in combinations(range(n), 3):
        gs = g[list(T)].sum(); Ys = Yh[list(T)]
        U = polar(R[list(T)].T); upd("polar", gs - loss(U, Ys), U)
        U = rule_A(R, Yh, T); upd("A", gs - loss(U, Ys), U)
        l, U, lab = rule_B(R, Yh, T); upd("B", gs - l, U[:, [lab.index(t) for t in T]])
        l, U, lab = rule_B(R, Yh, T, plus=True); upd("B+", gs - l, U[:, [lab.index(t) for t in T]])
        U = rule_J1(R, Yh, T); upd("J1", gs - loss(U, Ys), U)
        l, U = best_triple(R, Yh, T, rng); upd("C", gs - l, U)
    return res
