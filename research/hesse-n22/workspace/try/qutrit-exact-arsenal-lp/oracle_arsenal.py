"""Convex Y-oracle for Master A (float, CVXPY + Clarabel).

For a fixed frame (c, R) the variables are Z_u (2x2 Hermitian >= 0) with Y_u = V_u Z_u V_u^*,
V_u an orthonormal basis of r_u^perp, coordinates theta_u = (z11, z22, Re z12, Im z12).
Constraints (the Master-A surviving set, closed):
    S = 1,  MCUT <= s_u <= UT,
    Delta^P_{uv}(Y) >= margin           (real-embedded 3x3 LMIs, all ordered pairs),
    E_j[beta^B2(k,i,j)] >= margin        (SOC hypographs of C_opt, all (k,i)),
    J_Y(u) >= COST + margin              (finite axis list, refined by cutting planes).
Modes: 'repair' maximises the margin; 'row' maximises a Master-A group row  row @ x + loss
(every Master-A column is affine or concave in Y, so this is a convex program).
"""
import numpy as np
import cvxpy as cp
import torch as T
from features_arsenal import features, geometry, gates, jmin, indices, MCUT, UT, COST

E6 = np.eye(6)


def zbasis():
    return [np.array([[1, 0], [0, 0]], complex), np.array([[0, 0], [0, 1]], complex),
            np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex)]


def embed(M):
    return np.block([[M.real, -M.imag], [M.imag, M.real]])


class FrameModel:
    def __init__(self, c, R):
        self.c = np.asarray(c, float); self.R = np.asarray(R, complex)
        self.n = n = len(self.c)
        self.V = []
        for u in range(n):
            w, U = np.linalg.eigh(np.eye(3) - np.outer(self.R[u], self.R[u].conj()))
            self.V.append(U[:, 1:])
        Zb = zbasis()
        self.Yb = [[self.V[u] @ Z @ self.V[u].conj().T for Z in Zb] for u in range(n)]
        x = np.abs(self.R.conj() @ self.R.T) ** 2
        self.x = np.clip(x, 0, 1); self.t = 1 - self.x

    # complex coefficient vector (length 4n) of <a|Y_u|b>
    def fun(self, u, a, b):
        out = np.zeros(4 * self.n, complex)
        out[4 * u:4 * u + 4] = [a.conj() @ Y @ b for Y in self.Yb[u]]
        return out

    def trace_coef(self, u):
        out = np.zeros(4 * self.n)
        out[4 * u:4 * u + 4] = [1, 1, 0, 0]
        return out

    def Ymat(self, theta):
        th = np.asarray(theta).reshape(self.n, 4)
        return np.stack([sum(th[u, a] * self.Yb[u][a] for a in range(4)) for u in range(self.n)])

    def lmi(self, cons, mats, coefs, ell):
        """sum_i coefs_i * Y_{u_i}  - ell I >= 0 with mats = labels."""
        X = cp.Variable((6, 6), PSD=True)
        expr = -ell * E6
        for u, w in zip(mats, coefs):
            for a in range(4):
                expr = expr + (w * self.theta[4 * u + a]) * embed(self.Yb[u][a])
        cons.append(X == expr)

    def build(self, margin_var=False, axes=(), extra_pairs=True):
        n, c = self.n, self.c
        th = self.theta = cp.Variable(4 * n)
        cons = []
        self.marg = cp.Variable() if margin_var else 0
        mg = self.marg
        for u in range(n):
            z = th[4 * u:4 * u + 4]
            cons.append(cp.SOC(z[0] + z[1], cp.hstack([z[0] - z[1], 2 * z[2], 2 * z[3]])))
        sc = np.stack([self.trace_coef(u) for u in range(n)])
        self.s = s = sc @ th
        cons.append(c @ s == 1)
        cons += [s >= MCUT + mg, s <= UT]
        self.ell = {}
        for u in range(n):
            for v in range(n):
                if u == v: continue
                l = cp.Variable()
                self.ell[(u, v)] = l
                self.lmi(cons, [v, u], [1, -1], l)
                cons.append(s[u] + l - (2 * s[u] + s[v]) / 12 >= mg)
        # bary eq.(P) hypographs (used by the objective only)
        self.ellb = {}
        for u in range(n):
            l = cp.Variable(); self.ellb[u] = l
            self.lmi(cons, list(range(n)) + [u], [cu / 3 for cu in c] + [-1], l)
        # B2 hypographs
        self.C = {}
        R = self.R
        for k in range(n):
            for j in range(n):
                if j == k or self.t[k, j] < 1e-9: continue
                a1 = np.real(self.fun(k, R[j], R[j])) @ th
                b1 = np.real(self.fun(j, R[k], R[k])) @ th
                Cv = cp.Variable(); self.C[(k, j)] = Cv
                tt, xx = self.t[k, j], self.x[k, j]
                cons.append(cp.SOC(a1 + b1 - 2 * tt * Cv, cp.hstack([np.sqrt(tt) * (a1 + b1), np.sqrt(xx) * (a1 - b1)])))
        self.q = lambda k, i: np.real(self.fun(i, R[k], R[k])) @ th
        for k in range(n):
            tail = 0
            for j in range(n):
                if (k, j) in self.C:
                    tail = tail + c[j] / 2 * self.t[k, j] * (self.C[(k, j)] - s[j] / 12)
            for i in range(n):
                cons.append((s[i] - self.q(k, i)) / 2 - (s[k] + s[i]) / 12 + tail >= mg)
        self.cons = cons
        self.axes = []
        for u in list(axes) + [R[a] for a in range(n)]:
            self.add_axis(u)
        return cons

    def add_axis(self, u):
        u = np.asarray(u, complex); u = u / np.linalg.norm(u)
        coef = np.zeros(4 * self.n)
        for l in range(self.n):
            coef += self.c[l] * abs(u.conj() @ self.R[l]) ** 2 * np.real(self.fun(l, u, u))
        self.cons.append(coef @ self.theta >= COST + self.marg)
        self.axes.append(u)

    def solve(self, objective, max_cuts=4, verbose=False):
        """Solve, then add J axes found by the float all-axis search until it passes."""
        for it in range(max_cuts + 1):
            prob = cp.Problem(cp.Maximize(objective), self.cons)
            try:
                prob.solve(solver=cp.CLARABEL, verbose=verbose)
            except cp.error.SolverError:
                return None, None, 'solver error'
            if prob.status not in ('optimal', 'optimal_inaccurate'):
                return None, None, prob.status
            th = self.theta.value
            Y = self.Ymat(th)
            c_t = T.as_tensor(self.c)[None]; R_t = T.as_tensor(self.R)[None]; Y_t = T.as_tensor(Y)[None]
            val, ax = jmin(c_t, R_t, Y_t, axis=True)
            if float(val[0]) >= COST - 1e-9 or it == max_cuts:
                return prob.value, Y, prob.status + ('' if float(val[0]) >= COST - 1e-9 else ' J-unresolved')
            self.add_axis(ax[0].numpy())
        return None, None, 'cuts'


def repair(c, R, cap=0.05):
    m = FrameModel(c, R)
    m.build(margin_var=True)
    m.cons.append(m.marg <= cap)
    val, Y, status = m.solve(m.marg)
    return val, Y, status


def special_names(name):
    return name.startswith('eqP ') or name.startswith('bary eqP ') or name.startswith('B2 ')


def group_objective(m, key, x, names, loss='Core-6'):
    """cvxpy objective for the pair-merged group `key` of Master A with multipliers x (dict)."""
    n, c, R = m.n, m.c, m.R
    th = m.theta
    dev = T.device('cpu')
    ix = indices(n, dev)
    gid = ix['keys'].index(tuple(key))
    rows = ix['rows'][ix['groups'] == gid].tolist()
    # ---- linear part by exact extraction on the basis tuples (all non-special Master-A columns)
    Ys = np.zeros((1 + 4 * n, n, 3, 3), complex)
    for u in range(n):
        for a in range(4):
            Ys[1 + 4 * u + a, u] = m.Yb[u][a]
    bt = Ys.shape[0]
    ct = T.as_tensor(c)[None].expand(bt, n).clone(); Rt = T.as_tensor(R)[None].expand(bt, n, 3).clone()
    f = features(ct, Rt, T.as_tensor(Ys), extended=False)
    lin = np.zeros(len(f['names']))
    for col, nm in enumerate(f['names']):
        if nm in x and not special_names(nm) and f['kinds'][col] != 'loss':
            lin[col] = x[nm]
    vals = (f['summed'][:, gid, :].numpy() @ lin)
    obj = vals[0] + (vals[1:] - vals[0]) @ th
    # ---- special concave parts, row by row
    prob = (f['prob'][0]).numpy(); mass = float(f['mass'][0, gid])
    rowlist = ix['rows'].tolist()
    s = m.s
    for r in rows:
        k, i, j = r
        w_r = prob[rowlist.index(r)] / mass
        W = {'1': 1.0, 'c_k': c[k], 't_ki': m.t[k, i], 'x_ki': m.x[k, i]}
        mk = 3 - c[k]
        for (u, v, nm) in ((k, i, 'k,i'), (i, k, 'i,k'), (i, j, 'i,j')):
            alpha = sum(x.get(f'eqP {nm} *{wn}', 0) * wv for wn, wv in W.items()) * w_r
            if alpha == 0: continue
            if u == v:
                obj = obj + alpha * (3 / 4) * s[u]
            else:
                obj = obj + alpha * (s[u] + m.ell[(u, v)] - (2 * s[u] + s[v]) / 12)
        for (u, nm) in ((k, 'k'), (i, 'i')):
            beta = sum(x.get(f'bary eqP {nm} *{wn}', 0) * wv for wn, wv in W.items() if wn in ('1', 'c_k')) * w_r
            if beta == 0: continue
            obj = obj + beta * (s[u] + m.ellb[u] - (2 * s[u] + 1 / 3) / 12)
        gam = sum(x.get(f'B2 *{wn}', 0) * wv for wn, wv in W.items()) * w_r
        if gam:
            term = (s[i] - m.q(k, i)) / 2 - (s[k] + s[i] + mk * m.t[k, j] * s[j] / 2) / 12
            if (k, j) in m.C:
                term = term + mk * m.t[k, j] / 2 * m.C[(k, j)]
            obj = obj + gam * term
    if len(key) == 3:
        T3 = tuple(key)
        lam = 0.0
        X = R[list(T3)].T
        vol = abs(np.linalg.det(X)) ** 2
        for r in rows:
            k = r[0]; mk = 3 - c[k]
            lam += prob[rowlist.index(r)] / mass * mk * mk / 2 * vol
        if lam > 0:
            L = cp.Variable()
            for branch in triple_branches(m, T3, loss):
                m.cons.append(L <= branch)
            obj = obj + lam * L
    return obj


def triple_branches(m, T3, loss):
    R = m.R; th = m.theta
    X = R[list(T3)].T
    u, sv, vh = np.linalg.svd(X)
    W = u @ vh
    out = []

    def e(lbl, a, b):  # complex coefficient expression of <a|Y_lbl|b>
        co = m.fun(lbl, a, b)
        return np.real(co) @ th, np.imag(co) @ th
    for h in range(3):
        v, w = (h + 1) % 3, (h + 2) % 3
        wv, ww, wh = W[:, v], W[:, w], W[:, h]
        Zh = e(T3[h], wh, wh)[0]
        tv = e(T3[v], wv, wv)[0] + e(T3[v], ww, ww)[0]
        tw = e(T3[w], wv, wv)[0] + e(T3[w], ww, ww)[0]
        dvv = e(T3[v], wv, wv)[0] - e(T3[w], wv, wv)[0]
        dww = e(T3[v], ww, ww)[0] - e(T3[w], ww, ww)[0]
        re1, im1 = e(T3[v], wv, ww); re2, im2 = e(T3[w], wv, ww)
        gapv = cp.hstack([dvv - dww, 2 * (re1 - re2), 2 * (im1 - im2)])
        out.append(Zh + (tv + tw - cp.norm(gapv)) / 2)
    if loss == 'Core-6':
        for h in range(3):
            v, w = (h + 1) % 3, (h + 2) % 3
            Qh = np.eye(3) - np.outer(R[T3[h]], R[T3[h]].conj())
            ev, U = np.linalg.eigh(Qh)
            e1, e2 = U[:, 1], U[:, 2]
            ta = e(T3[v], e1, e1)[0] + e(T3[v], e2, e2)[0]
            tb = e(T3[w], e1, e1)[0] + e(T3[w], e2, e2)[0]
            d11 = e(T3[v], e1, e1)[0] - e(T3[w], e1, e1)[0]
            d22 = e(T3[v], e2, e2)[0] - e(T3[w], e2, e2)[0]
            r1, i1 = e(T3[v], e1, e2); r2, i2 = e(T3[w], e1, e2)
            out.append((ta + tb - cp.norm(cp.hstack([d11 - d22, 2 * (r1 - r2), 2 * (i1 - i2)]))) / 2)
    return out


def oracle_row(c, R, key, x, loss='Core-6'):
    m = FrameModel(c, R)
    m.build(margin_var=False)
    obj = group_objective(m, key, x, None, loss)
    val, Y, status = m.solve(obj)
    return val, Y, status
