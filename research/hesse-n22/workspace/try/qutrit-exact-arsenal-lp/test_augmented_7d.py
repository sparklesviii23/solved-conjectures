"""Stage 2 (float): pointwise test of Master-A multipliers on augmented local tuples.

A local tuple is (c_kappa, R_kappa, Y_kappa, Ybar) for a 3-label group (7 real geometric
parameters theta1, theta2, theta3, phi, c0, c1, c2) or a 2-label group (theta1, c0, c1).
For fixed geometry the group row  row @ x + loss  is concave in (Y_kappa, Ybar) and is
maximised exactly (Clarabel) over the closed local domain

    Z_u >= 0, MCUT <= s_u, 5/18 - <r_u|Ybar|r_u> - s_u/12 >= 0,
    Delta^P_{uv} >= 0 (u != v in kappa),  tr Ybar = 1/3,  Ybar >= BARY I,
    Ybar >= (1/3) sum_kappa c_u Y_u,  s_u + lambda_min(Ybar - Y_u) - (2 s_u + 1/3)/12 >= 0,
    [--lock]  every labelled basis with labels in kappa fails (3-label SDP dual feasibility).

The outer maximisation over geometry is a float multistart search.  Nothing here is exact.
"""
import argparse, json, math, time
from pathlib import Path
import numpy as np
import torch as T
import cvxpy as cp
from scipy.optimize import minimize
from features_arsenal import features, MCUT, UT, COST, BARY, CMAX
from oracle_arsenal import zbasis, embed, special_names, triple_branches

HERE = Path(__file__).resolve().parent
E6 = np.eye(6)


def herm_basis():
    out = []
    for a in range(3):
        M = np.zeros((3, 3), complex); M[a, a] = 1; out.append(M)
    for a, b in ((0, 1), (0, 2), (1, 2)):
        M = np.zeros((3, 3), complex); M[a, b] = M[b, a] = 1; out.append(M)
        M = np.zeros((3, 3), complex); M[a, b] = -1j; M[b, a] = 1j; out.append(M)
    return out


HB = herm_basis()


class LocalModel:
    def __init__(self, c, R):
        self.c = np.asarray(c, float); self.R = np.asarray(R, complex); self.n = n = len(c)
        self.V = []
        for u in range(n):
            w, U = np.linalg.eigh(np.eye(3) - np.outer(self.R[u], self.R[u].conj()))
            self.V.append(U[:, 1:])
        self.Yb = [[self.V[u] @ Z @ self.V[u].conj().T for Z in zbasis()] for u in range(n)]
        x = np.abs(self.R.conj() @ self.R.T) ** 2
        self.x = np.clip(x, 0, 1); self.t = 1 - self.x

    def fun(self, u, a, b):
        out = np.zeros(4 * self.n, complex)
        out[4 * u:4 * u + 4] = [a.conj() @ Y @ b for Y in self.Yb[u]]
        return out

    def ybar_fun(self, a, b):
        return np.array([a.conj() @ H @ b for H in HB])

    def psd(self, terms, ell=0.0):
        """sum of (scalar expression, 3x3 Hermitian constant) - ell I >= 0."""
        X = cp.Variable((6, 6), PSD=True)
        expr = -ell * E6
        for coef, M in terms:
            expr = expr + coef * embed(M)
        self.cons.append(X == expr)

    def Yterms(self, u, w):
        return [(w * self.theta[4 * u + a], self.Yb[u][a]) for a in range(4)]

    def Bterms(self, w):
        return [(w * self.phi[b], HB[b]) for b in range(9)]

    def build(self, lock=False):
        n, c, R = self.n, self.c, self.R
        th = self.theta = cp.Variable(4 * n)
        ph = self.phi = cp.Variable(9)
        cons = self.cons = []
        for u in range(n):
            z = th[4 * u:4 * u + 4]
            cons.append(cp.SOC(z[0] + z[1], cp.hstack([z[0] - z[1], 2 * z[2], 2 * z[3]])))
        s = self.s = cp.hstack([th[4 * u] + th[4 * u + 1] for u in range(n)])
        cons.append(ph[0] + ph[1] + ph[2] == 1 / 3)
        self.psd(self.Bterms(1.0), BARY)
        self.psd(self.Bterms(1.0) + sum((self.Yterms(u, -c[u] / 3) for u in range(n)), []))
        self.ybr = lambda u: np.real(self.ybar_fun(R[u], R[u])) @ ph
        for u in range(n):
            cons.append(s[u] >= MCUT)
            cons.append(5 / 18 - self.ybr(u) - s[u] / 12 >= 0)
        self.ell = {}
        for u in range(n):
            for v in range(n):
                if u == v: continue
                l = cp.Variable(); self.ell[(u, v)] = l
                self.psd(self.Yterms(v, 1.0) + self.Yterms(u, -1.0), l)
                cons.append(s[u] + l - (2 * s[u] + s[v]) / 12 >= 0)
        self.ellb = {}
        for u in range(n):
            l = cp.Variable(); self.ellb[u] = l
            self.psd(self.Bterms(1.0) + self.Yterms(u, -1.0), l)
            cons.append(s[u] + l - (2 * s[u] + 1 / 3) / 12 >= 0)
        self.C = {}
        for k in range(n):
            for j in range(n):
                if j == k or self.t[k, j] < 1e-9: continue
                a1 = np.real(self.fun(k, R[j], R[j])) @ th
                b1 = np.real(self.fun(j, R[k], R[k])) @ th
                Cv = cp.Variable(); self.C[(k, j)] = Cv
                tt, xx = self.t[k, j], self.x[k, j]
                cons.append(cp.SOC(a1 + b1 - 2 * tt * Cv, cp.hstack([np.sqrt(tt) * (a1 + b1), np.sqrt(xx) * (a1 - b1)])))
        self.q = lambda k, i: np.real(self.fun(i, R[k], R[k])) @ th
        if lock and n == 3:
            hv = cp.Variable(9); d = cp.Variable(3)
            for u in range(3):
                X = cp.Variable((6, 6), PSD=True)
                expr = -d[u] * E6
                for a in range(4): expr = expr + self.theta[4 * u + a] * embed(self.Yb[u][a])
                for b in range(9): expr = expr - hv[b] * embed(HB[b])
                cons.append(X == expr)
            cons.append(hv[0] + hv[1] + hv[2] + cp.sum(d) >= cp.sum(s) / 12)

    def objective(self, x, loss='Core-6'):
        n, c, R = self.n, self.c, self.R
        key = tuple(range(n))
        bt = 1 + 4 * n + 9
        Ys = np.zeros((bt, n, 3, 3), complex); Yb = np.zeros((bt, 3, 3), complex)
        for u in range(n):
            for a in range(4): Ys[1 + 4 * u + a, u] = self.Yb[u][a]
        for b in range(9): Yb[1 + 4 * n + b] = HB[b]
        ct = T.as_tensor(c)[None].expand(bt, n).clone(); Rt = T.as_tensor(R)[None].expand(bt, n, 3).clone()
        f = features(ct, Rt, T.as_tensor(Ys), extended=False, S=T.ones(bt, dtype=T.float64), Ybar=T.as_tensor(Yb))
        gid = f['keys'].index(key)
        lin = np.array([x.get(nm, 0.0) if (not special_names(nm) and f['kinds'][a] != 'loss') else 0.0
                        for a, nm in enumerate(f['names'])])
        vals = f['summed'][:, gid, :].numpy() @ lin
        obj = vals[0] + (vals[1:1 + 4 * n] - vals[0]) @ self.theta + (vals[1 + 4 * n:] - vals[0]) @ self.phi
        from features_arsenal import indices
        ix = indices(n, T.device('cpu'))
        rows = ix['rows'][ix['groups'] == gid].tolist()
        allrows = ix['rows'].tolist()
        prob = f['prob'][0].numpy(); mass = float(f['mass'][0, gid])
        s = self.s
        for r in rows:
            k, i, j = r
            w_r = prob[allrows.index(r)] / mass
            W = {'1': 1.0, 'c_k': c[k], 't_ki': self.t[k, i], 'x_ki': self.x[k, i]}
            mk = 3 - c[k]
            for (u, v, nm) in ((k, i, 'k,i'), (i, k, 'i,k'), (i, j, 'i,j')):
                alpha = sum(x.get(f'eqP {nm} *{wn}', 0) * wv for wn, wv in W.items()) * w_r
                if alpha == 0: continue
                obj = obj + (alpha * 0.75 * s[u] if u == v else alpha * (s[u] + self.ell[(u, v)] - (2 * s[u] + s[v]) / 12))
            for (u, nm) in ((k, 'k'), (i, 'i')):
                beta = sum(x.get(f'bary eqP {nm} *{wn}', 0) * wv for wn, wv in W.items() if wn in ('1', 'c_k')) * w_r
                if beta: obj = obj + beta * (s[u] + self.ellb[u] - (2 * s[u] + 1 / 3) / 12)
            gam = sum(x.get(f'B2 *{wn}', 0) * wv for wn, wv in W.items()) * w_r
            if gam:
                term = (s[i] - self.q(k, i)) / 2 - (s[k] + s[i] + mk * self.t[k, j] * s[j] / 2) / 12
                if (k, j) in self.C: term = term + mk * self.t[k, j] / 2 * self.C[(k, j)]
                obj = obj + gam * term
        if n == 3:
            vol = abs(np.linalg.det(R.T)) ** 2
            lam = sum(prob[allrows.index(r)] / mass * (3 - c[r[0]]) ** 2 / 2 * vol for r in rows)
            if lam > 1e-14:
                L = cp.Variable()
                for br in triple_branches(self, (0, 1, 2), loss):
                    self.cons.append(L <= br)
                obj = obj + lam * L
        return obj


def rays3(p):
    t1, t2, t3, ph = p[:4]
    r0 = np.array([1, 0, 0], complex)
    r1 = np.array([math.cos(t1), math.sin(t1), 0], complex)
    r2 = np.array([math.cos(t2), math.sin(t2) * math.cos(t3) * complex(math.cos(ph), math.sin(ph)), math.sin(t2) * math.sin(t3)])
    return np.stack([r0, r1, r2])


def rays2(p):
    t1 = p[0]
    return np.stack([np.array([1, 0, 0], complex), np.array([math.cos(t1), math.sin(t1), 0], complex)])


def local_value(c, R, x, loss='Core-6', lock=False):
    """max over the local domain of the group row; None if the geometry or domain is empty."""
    c = np.asarray(c, float)
    if c.min() <= 0 or c.max() > CMAX: return None, None
    M = sum(cu * np.outer(r, r.conj()) for cu, r in zip(c, R))
    if np.linalg.eigvalsh(M)[-1] > 1 + 1e-12: return None, None
    m = LocalModel(c, R)
    m.build(lock=lock)
    obj = m.objective(x, loss)
    prob = cp.Problem(cp.Maximize(obj), m.cons)
    try:
        prob.solve(solver=cp.CLARABEL)
    except cp.error.SolverError:
        return None, 'solver'
    if prob.status not in ('optimal', 'optimal_inaccurate'):
        return None, prob.status
    return prob.value, (m.theta.value, m.phi.value)


def unpack(p, size):
    if size == 3:
        return np.clip(p[4:7], 1e-4, CMAX), rays3(p)
    return np.clip(p[1:3], 1e-4, CMAX), rays2(p)


def search(x, size, loss, samples, polish, seed, lock):
    rng = np.random.default_rng(seed)
    pts = []
    t0 = time.time()
    for _ in range(samples):
        if size == 3:
            p = np.r_[rng.uniform(0, np.pi / 2, 3), rng.uniform(0, 2 * np.pi), rng.uniform(0.02, CMAX, 3)]
        else:
            p = np.r_[rng.uniform(0, np.pi / 2), rng.uniform(0.02, CMAX, 2)]
        c, R = unpack(p, size)
        v, _ = local_value(c, R, x, loss, lock)
        if v is not None: pts.append((v, p))
    pts.sort(key=lambda z: -z[0])
    best = list(pts[:polish])
    out = []
    for v0, p0 in best:
        def f(p):
            c, R = unpack(p, size)
            v, _ = local_value(c, R, x, loss, lock)
            return 1.0 if v is None else -v
        r = minimize(f, p0, method='Powell', options=dict(maxfev=250, xtol=1e-5, ftol=1e-9))
        out.append((-r.fun, r.x.tolist(), v0))
    out.sort(key=lambda z: -z[0])
    return dict(evaluated=len(pts), sampled=samples, seconds=time.time() - t0,
                sample_max=pts[0][0] if pts else None, polished=out,
                fraction_positive=float(np.mean([v > 0 for v, _ in pts])) if pts else None)


def local_row(c, R, sol, names, size):
    """Exact-arithmetic-free float row of the local group at an optimiser (for the master LP)."""
    th, ph = sol
    m = LocalModel(c, R)
    n = len(c)
    Y = np.stack([sum(th[4 * u + a] * m.Yb[u][a] for a in range(4)) for u in range(n)])
    Yb = sum(ph[b] * HB[b] for b in range(9))
    f = features(T.as_tensor(c)[None], T.as_tensor(R)[None], T.as_tensor(Y)[None], extended=False,
                 S=T.ones(1, dtype=T.float64), Ybar=T.as_tensor(Yb)[None])
    gid = f['keys'].index(tuple(range(n)))
    row = f['summed'][0, gid].numpy()
    pos = {nm: a for a, nm in enumerate(f['names'])}
    return np.array([row[pos[nm]] for nm in names])


def refine(a):
    from run_arsenal import solve, BIG
    f = np.load(a.master)
    names = [str(n) for n in f['names']]
    loss = 'G1' if 'G1' in Path(a.master).name else 'Core-6'
    lossname = 'loss ' + loss
    kinds = ['tau' if n == 'tau' else 'free' if lo == -np.inf or lo < 0 else 'pos'
             for n, (lo, hi) in zip(names, f['bounds'])]
    bounds = [(0, None) if k == 'tau' else (-BIG, BIG) if k == 'free' else (0, BIG) for k in kinds]
    rows = [r for r in f['rows']]
    allnames = names + [lossname]
    hist = []
    rng = np.random.default_rng(a.seed)
    x = {n: float(v) for n, v in zip(names, f['multipliers'])}
    active = []
    for it in range(a.iters):
        found = 0; worst = -np.inf
        for size in (2, 3):
            r = search(x, size, loss, a.samples, a.polish, int(rng.integers(1 << 30)), a.lock)
            for v, p, _ in r['polished']:
                worst = max(worst, v)
                if v > 1e-6:
                    c, R = unpack(np.array(p), size)
                    val, sol = local_value(c, R, x, loss, a.lock)
                    if val is None: continue
                    rows.append(local_row(c, R, sol, allnames, size)); found += 1
        hist.append(dict(iteration=it, tau=x['tau'], max_violation=worst, added=found, rows=len(rows)))
        print('float refine %d: tau %.9f local max violation %.6g, added %d rows' % (it, x['tau'], worst, found), flush=True)
        if found == 0: break
        sol, active, dual = solve(np.array(rows), bounds, active)
        x = {n: float(v) for n, v in zip(names, sol)}
        if x['tau'] >= 1 / 12:
            print('float refine: tau %.9f >= 1/12 after adding local rows' % x['tau'], flush=True)
            hist.append(dict(iteration=it + 1, tau=x['tau'], stop='tau above 1/12', rows=len(rows)))
            break
    if a.out:
        np.savez_compressed(Path(a.out).with_suffix('.npz'), rows=np.array(rows), names=np.array(allnames),
                            multipliers=np.array([x[n] for n in names]))
        Path(a.out).with_suffix('.json').write_text(json.dumps(hist, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('master', help='npz written by run_arsenal.py (A-Core-6.npz or A-G1.npz)')
    ap.add_argument('--samples', type=int, default=200)
    ap.add_argument('--polish', type=int, default=4)
    ap.add_argument('--seed', type=int, default=7)
    ap.add_argument('--lock', action='store_true')
    ap.add_argument('--out', default=None)
    ap.add_argument('--refine', action='store_true')
    ap.add_argument('--iters', type=int, default=30)
    a = ap.parse_args()
    if a.refine:
        return refine(a)
    f = np.load(a.master)
    x = {str(n): float(v) for n, v in zip(f['names'], f['multipliers'])}
    loss = 'G1' if 'G1' in Path(a.master).name else 'Core-6'
    res = {'master': a.master, 'tau': x['tau'], 'loss': loss, 'lock': a.lock}
    for size in (2, 3):
        res[f'D{size}'] = search(x, size, loss, a.samples, a.polish, a.seed + size, a.lock)
        r = res[f'D{size}']
        print('float D%d: tau %.9f, %d/%d feasible samples, sample max %.6g, fraction > 0: %.3f, polished max %.6g (%.0fs)' % (
            size, x['tau'], r['evaluated'], r['sampled'], r['sample_max'], r['fraction_positive'],
            r['polished'][0][0] if r['polished'] else float('nan'), r['seconds']), flush=True)
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1))


if __name__ == '__main__':
    main()
