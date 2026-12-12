"""FLOAT LP fitter for ququart band tables (mirror of verify4.py).

Unknowns: per active node (A,B,C,D,lam), plus mu, nu, glob, eta, beta.
Every row/pair inequality of verify4 is linear in these (theta=eta, beta enter linearly),
so one LP maximises a common margin t. Pair polynomials are imposed through
Bernstein coefficients on two halves of each exact vertex interval (a sufficient
condition); cutting planes keep the LP small. Output is a candidate JSON that
must still pass verify4 in exact arithmetic. Nothing here is a proof.
"""
import json, sys, time, os
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify4 as V

NV = 5  # per-node unknowns


def fl(x):
    return float(x)


def bern_rows(poly, l, r, halves=2):
    """poly: (4, L) monomial coeffs in x (local-linear). Return Bernstein coeff rows (4*halves, L)."""
    out = []
    edges = np.linspace(l, r, halves+1)
    for a, b in zip(edges[:-1], edges[1:]):
        h = b-a
        # coefficients in tau, x = a + h tau
        c0, c1, c2, c3 = poly
        d0 = c0+c1*a+c2*a*a+c3*a**3
        d1 = h*(c1+2*c2*a+3*c3*a*a)
        d2 = h*h*(c2+3*c3*a)
        d3 = h**3*c3
        out += [d0, d0+d1/3, d0+2*d1/3+d2/3, d0+d1+d2+d3]
    return np.array(out)


class Band:
    def __init__(self, v, v3, ml, mh, P, S, strategy='cheap', spread=True, eigen=True, extra=True):
        self.v, self.v3, self.ml, self.mh = F(v), F(v3), F(ml), F(mh)
        self.P, self.S = [F(x) for x in P], [F(x) for x in S]
        self.strategy, self.spread, self.eigen, self.extra = strategy, spread, eigen, extra
        self.cells = V.band_cells(self.v, self.ml, self.P, self.S)
        self.active = V.active_nodes(self.cells)
        self.idx = {n: k for k, n in enumerate(self.active)}
        self.N = NV*len(self.active)+5  # + mu nu glob eta beta
        self.iMU, self.iNU, self.iG, self.iE, self.iB = range(NV*len(self.active), self.N)
        w, same, gain, polys = V.poly4(self.v)
        self.w, self.same, self.gain = fl(w)+float(os.environ.get("DW", 0)), fl(same), fl(gain)
        self.polys = [np.array([fl(c) for c in p]) for p in polys]

    # ---------------- rows
    def row_constraints(self):
        v, mh, ml = fl(self.v), fl(self.mh), fl(self.ml)
        alpha, b3, K3 = [fl(x) for x in V.plant_constants(self.v, self.v3)]
        k = 1/3-alpha
        inv3 = np.array([[fl(x) for x in r] for r in V.binverse(3)])
        inv2 = np.array([[fl(x) for x in r] for r in V.binverse(2)])
        P, S = [fl(x) for x in self.P], [fl(x) for x in self.S]
        rows = []
        gain, w, same = self.gain, self.w, self.same
        for i, j in self.cells:
            nodes = [(i+a, j+b) for a, b in product(range(2), repeat=2)]
            vals = np.zeros((4, 3, self.N+1))
            for a in range(4):
                x = a/3; p = P[i]*(1-x)+P[i+1]*x
                for b in range(3):
                    y = b/2; s = S[j]*(1-y)+S[j+1]*y
                    co = ((1-x)*(1-y), (1-x)*y, x*(1-y), x*y)
                    e = np.zeros(self.N+1)
                    # base
                    e[self.iG] += p*(1-v/K3)
                    e[-1] += p*((w-v)*s+3*v*same*s*p*p)
                    e[self.iB] += p*gain*v*(1-mh)/4
                    e[self.iE] += p*gain*3*p*k*(s-1)
                    if self.strategy in ('direct', 'cheap'):
                        e[self.iE] -= p*gain*(3*p*k*(s-1)+1/12)
                        if self.strategy == 'direct':
                            e[self.iE] += p*gain*4*p*k*(s-1)
                        else:
                            q = 1/16
                            cheap = q*ml/4-max(0, q-p)*((1-3*alpha)*mh-alpha*s)
                            e[self.iE] += p*gain*(4*p*k*(s-mh)+4/3*cheap)
                    for c, nd in zip(co, nodes):
                        o = NV*self.idx[nd]
                        e[o+0] += p*3*c*(1-p)
                        e[o+1] += p*3*c*(0.25-p)
                        e[o+2] += p*3*c*0.25
                        e[o+3] += p*3*c*(1-p*s)
                        e[o+4] += p*c*alpha*s
                    e[self.iNU] -= p*(s-1)
                    e[-1] -= p*1e-11
                    e[self.iMU] -= (1-16*p)
                    vals[a, b] = e
            B = np.einsum('ia,jb,abn->ijn', inv3, inv2, vals).reshape(12, self.N+1)
            rows.append(B)
        return np.vstack(rows)

    # ---------------- pairs
    def pair_constraints(self, halves=2):
        v = fl(self.v)
        alpha, b3, K3 = [fl(x) for x in V.plant_constants(self.v, self.v3)]
        U, Vp, Y, X = self.polys
        P, S, ml = self.P, self.S, self.ml
        gain = self.gain
        one = np.array([1., 0, 0, 0]); xp = np.array([0., 1, 0, 0])
        Ls, gidx, info = [], [], []
        for m, n in combinations_with_replacement(self.active, 2):
            i, j = m; kk, l = n
            pl, ul = P[max(0, i-1)], P[max(0, kk-1)]
            sl, sh = S[max(0, j-1)], S[min(len(S)-1, j+1)]
            tl, th = S[max(0, l-1)], S[min(len(S)-1, l+1)]
            c1 = 1-3*(1-self.v)/4-(1-self.v)/4*tl/sh; c2 = 1-3*(1-self.v)/4-(1-self.v)/4*sl/th
            if min(c1, c2) < 0 or pl*sl+ul*tl+(1-pl-ul)*ml > 1:
                continue
            xmax = min(F(1), (1-4*pl)*(1-4*ul)/(16*pl*ul)) if pl and ul else F(1)
            p, s, u, t = fl(P[i]), fl(S[j]), fl(P[kk]), fl(S[l])
            # local basis: [a b c d la] of m (0..4), [e g h jj lb] of n (5..9), glob 10, eta 11, const 12
            L = 13
            def z():
                return np.zeros((4, L))
            stable = z(); stable[:, 12] += (s*u+t*p)*U+(s*p+t*u)*Vp
            stable[0, 0] -= 1; stable[0, 5] -= 1; stable[0, 3] -= t; stable[0, 8] -= s
            stable[1, 1] -= 1; stable[1, 6] -= 1
            if self.extra:
                cst = 4/3*(alpha-b3)
                stable[0, 4] += cst*t; stable[1, 4] -= cst*t
                stable[0, 9] += cst*s; stable[1, 9] -= cst*s
            first = z(); first[:, 12] += s*u*Y+s*p*X
            first[0, 11] += s*gain*u/3; first[0, 2] -= 1; first[0, 9] += 4/3*b3*s
            first[1, 9] -= 4/3*K3*s; first[1, 10] -= 4/3*s
            second = z(); second[:, 12] += t*p*Y+t*u*X
            second[0, 11] += t*gain*p/3; second[0, 7] -= 1; second[0, 4] += 4/3*b3*t
            second[1, 4] -= 4/3*K3*t; second[1, 10] -= 4/3*t
            if self.strategy in ('direct', 'cheap'):
                factor = gain/3 if self.strategy == 'direct' else -gain
                first[0, 11] += factor*s*u/3; first[1, 11] += 4*gain*s/9
                second[0, 11] += factor*t*p/3; second[1, 11] += 4*gain*t/9
            e1 = c1**2/(c1+c2*th/sl) if self.eigen and c1 else F(0)
            e2 = c2**2/(c2+c1*sh/tl) if self.eigen and c2 else F(0)
            vt = lambda q: np.vstack([np.zeros((1, L)), q[:3]])
            g = [NV*self.idx[m]+q for q in range(5)]+[NV*self.idx[n]+q for q in range(5)]+[self.iG, self.iE, self.N]
            for p1, p2, (lo, hi) in V.vertices(c1, c2, min(1, sl/th, tl/sh), self.v, xmax, self.spread, e1, e2):
                poly = stable+fl(p1[0])*first+fl(p1[1])*vt(first)+fl(p2[0])*second+fl(p2[1])*vt(second)
                Ls.append(bern_rows(poly, fl(lo), fl(hi), halves)); gidx.append(g); info.append((m, n))
        return Ls, gidx, info

    def assemble(self, Ls, gidx):
        """Sparse matrix (rows, N+1) from local blocks."""
        R = sum(b.shape[0] for b in Ls)
        rr, cc, vv = [], [], []
        r0 = 0
        for b, g in zip(Ls, gidx):
            k = b.shape[0]
            rr.append(np.repeat(np.arange(r0, r0+k), b.shape[1]))
            cc.append(np.tile(np.array(g), k))
            vv.append(b.ravel())
            r0 += k
        M = sp.csr_matrix((np.concatenate(vv), (np.concatenate(rr), np.concatenate(cc))), shape=(R, self.N+1))
        M.sum_duplicates()
        return M

    def solve(self, tcap=1e-3, bound=50., fix=None, verbose=True, iters=12):
        t0 = time.time()
        Rw = sp.csr_matrix(self.row_constraints())
        Ls, gidx, _ = self.pair_constraints()
        Pm = self.assemble(Ls, gidx)
        if verbose:
            print(f'  rows {Rw.shape[0]} pair-rows {Pm.shape[0]} vars {self.N} build {time.time()-t0:.1f}s', flush=True)
        # scale pair rows by row norm (excluding const) for conditioning
        nrm = np.sqrt(np.asarray(Pm[:, :-1].multiply(Pm[:, :-1]).sum(1)).ravel())+1e-12
        rnrm = np.sqrt(np.asarray(Rw[:, :-1].multiply(Rw[:, :-1]).sum(1)).ravel())+1e-12
        N = self.N
        bounds = [(-bound, bound)]*N
        for k in range(len(self.active)):
            bounds[NV*k+4] = (0, bound)
        bounds[self.iMU] = (-bound, 0); bounds[self.iNU] = (-bound, bound); bounds[self.iG] = (0, bound)
        bounds[self.iE] = (0, 1); bounds[self.iB] = (0, 1)
        if self.strategy == 'previous':
            bounds[self.iE] = (0, 0)
        if fix:
            for key, val in fix.items():
                ii = {'eta': self.iE, 'beta': self.iB, 'glob': self.iG}[key]
                bounds[ii] = (val, val)
        bounds.append((None, tcap))
        # active pair subset: start with a stride sample
        act = np.ones(Pm.shape[0], bool)
        res = None
        for it in range(iters):
            A = sp.vstack([Rw, Pm[act]]).tocsr()
            sc = np.concatenate([rnrm, nrm[act]])
            # constraint: A[:, :N] z + A[:, N] >= t*sc  ->  -A z + sc t <= A_const
            Aub = sp.hstack([-A[:, :N], sp.csr_matrix(sc[:, None])]).tocsr()
            bub = A[:, N].toarray().ravel()
            # eta+beta <= 1
            extra = sp.csr_matrix(([1., 1.], ([0, 0], [self.iE, self.iB])), shape=(1, N+1))
            Aub = sp.vstack([Aub, extra]).tocsr(); bub = np.append(bub, 1.)
            c = np.zeros(N+1); c[-1] = -1
            res = linprog(c, A_ub=Aub, b_ub=bub, bounds=bounds, method='highs',
                          options={'presolve': True, 'time_limit': 1800})
            if res.status != 0:
                print('  LP status', res.status, res.message); return None
            zz = np.append(res.x[:N], 1.)
            tt = res.x[-1]
            slack = Pm @ zz-tt*nrm
            bad = slack < -1e-12
            if verbose:
                print(f'  it {it} t={tt:.3e} active {act.sum()} violated {bad.sum()} minslack {slack.min():.2e} ({time.time()-t0:.1f}s)', flush=True)
            if not bad.any():
                break
            act |= bad
        self.z = res.x[:N]; self.t = res.x[-1]
        return self.t

    def export(self, scale=10**10, path=None):
        z = self.z
        def rnd(x):
            return int(round(x*scale))
        vals = []
        for k, nd in enumerate(self.active):
            row = [rnd(z[NV*k+q]) for q in range(5)]
            row[4] = max(0, row[4])
            vals.append(row)
        eta = F(int(np.floor(z[self.iE]*10**6)), 10**6) if self.strategy != 'previous' else F(0)
        beta = F(int(np.floor(z[self.iB]*10**6)), 10**6)
        eta = max(F(0), eta); beta = max(F(0), beta)
        d = {'v': str(self.v), 'v3': str(self.v3), 'ml': str(self.ml), 'mh': str(self.mh),
             'P': [str(x) for x in self.P], 'S': [str(x) for x in self.S], 'scale': scale,
             'values': vals, 'nodes': [list(n) for n in self.active],
             'moments': [min(0, rnd(z[self.iMU])), rnd(z[self.iNU])],
             'eta': str(eta), 'beta': str(beta), 'spread': self.spread, 'eigen': self.eigen,
             'omega': '0', 'strategy': self.strategy, 'global': str(F(max(0, rnd(z[self.iG])), scale)),
             'extra': self.extra, 'float_margin': self.t}
        if path:
            with open(path, 'w') as f:
                json.dump(d, f, separators=(',', ':'))
        return d


def sgrid(ml, mh, v, n=6, dec=10**4):
    R = 4/(1-F(v))-3
    lo, hi = float(F(ml)), float(R*F(mh))
    g = np.geomspace(lo, hi, n)
    S = [F(ml)]+[F(int(round(x*dec)), dec) for x in g[1:-1]]+[R*F(mh)]
    return S


def pgrid(n=8):
    return [F(k, 4*n) for k in range(n+1)]


if __name__ == '__main__':
    v, v3, ml, mh = sys.argv[1:5]
    strat = sys.argv[5] if len(sys.argv) > 5 else 'cheap'
    ns = int(sys.argv[6]) if len(sys.argv) > 6 else 6
    npg = int(sys.argv[7]) if len(sys.argv) > 7 else 8
    b = Band(v, v3, ml, mh, pgrid(npg), sgrid(ml, mh, v, ns), strategy=strat)
    t = b.solve()
    print('RESULT', v, v3, ml, mh, strat, ns, npg, 't=%.4e' % t if t is not None else 'infeasible', flush=True)
    if t is not None and t > 0 and len(sys.argv) > 8:
        b.export(path=sys.argv[8])
