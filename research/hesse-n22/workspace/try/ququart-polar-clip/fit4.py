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

NV = 7  # per-node unknowns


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
    def __init__(self, v, v3, ml, mh, P, S, strategy='adaptive', spread=True, eigen=True, extra=True):
        self.c=float(os.environ.get("ROT","0.285"))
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
        r=self.c**2; da=K3*r*(1.36603*v+alpha); db=K3*r*(.36603*v-alpha); q=(1-self.c)**2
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
                    e[self.iG] += p*(1-v/K3-1.73206*v*r*s*(1-4*p))
                    e[-1] += p*((w-v)*s+3*v*same*s*p*p)
                    e[self.iB] += p*gain*v*(1-mh)/4
                    e[self.iE] += p*gain*(v/4-k*mh)
                    for c, nd in zip(co, nodes):
                        o = NV*self.idx[nd]
                        e[o+0] += p*3*c*(1-p)
                        e[o+1] += p*3*c*(0.25-p)
                        e[o+2] += p*3*c*0.25
                        e[o+3] += p*3*c*(1-p*s)
                        e[o+4] += p*c*(alpha-da*(1-4*p))*s
                    e[self.iNU] -= p*(s-1)
                    e[-1] -= p*1e-11
                    e[self.iMU] -= (1-16*p)
                    vals[a, b] = e
            B = np.einsum('ia,jb,abn->ijn', inv3, inv2, vals).reshape(12, self.N+1)
            rows.append(B)
            # Spare law budget in Bernstein degree (2,1) on this cell
            for b in range(2):
                for degree in range(3):
                    amax = min(degree,1)
                    e = np.zeros(self.N+1)
                    e[self.iE] = 1.
                    for a in range(max(degree-1,0), amax+1):
                        coef = 0.5 if degree==1 else 1.
                        p = P[i+degree-a]
                        o = NV*self.idx[i+a,j+b]
                        e[o+5] -= coef*(1-4*p)
                        e[o+6] -= coef*(1-p)
                    rows.append(e[None,:])
        return np.vstack(rows)

    # ---------------- pairs
    def pair_constraints(self, halves=2):
        v = fl(self.v)
        alpha, b3, K3 = [fl(x) for x in V.plant_constants(self.v, self.v3)]
        U, Vp, Y, X = self.polys
        r=self.c**2; da=K3*r*(1.36603*v+alpha); db=K3*r*(.36603*v-alpha); q=(1-self.c)**2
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
            L = 16
            def z():
                return np.zeros((4, L))
            stable = z(); stable[:, 15] += (s*u+t*p)*U+(s*p+t*u)*Vp
            stable[0, 0] -= 1; stable[0, 7] -= 1; stable[0, 3] -= t; stable[0, 10] -= s
            stable[1, 1] -= 1; stable[1, 8] -= 1
            if self.extra:
                cst = 4/3*(alpha-b3)
                stable[0, 4] += cst*t; stable[1, 4] -= (cst+4/3*db)*t
                stable[0, 11] += cst*s; stable[1, 11] -= (cst+4/3*db)*s
            first = z(); first[:, 15] += s*u*Y+s*p*X
            first[0, 2] -= 1; first[0, 11] += 4/3*b3*s
            first[1, 11] -= 4/3*q*K3*s; first[1, 14] -= 4/3*q*s
            second = z(); second[:, 15] += t*p*Y+t*u*X
            second[0, 9] -= 1; second[0, 4] += 4/3*b3*t
            second[1, 4] -= 4/3*q*K3*t; second[1, 14] -= 4/3*q*t
            for o, cost, mat in [(5, t, second), (12, s, first)]:
                dc = gain/3*(1/3-alpha)*(fl(self.mh)-cost)
                stable[1, o] += 4*dc; stable[0, o+1] += dc
                mat[1, o] += 4*gain*cost/9; mat[0, o+1] += gain*cost/9
            e1 = c1**2/(c1+c2*th/sl) if self.eigen and c1 else F(0)
            e2 = c2**2/(c2+c1*sh/tl) if self.eigen and c2 else F(0)
            vt = lambda q: np.vstack([np.zeros((1, L)), q[:3]])
            g = [NV*self.idx[m]+q for q in range(NV)]+[NV*self.idx[n]+q for q in range(NV)]+[self.iG, self.N]
            c=F(os.environ.get("ROT","0.268"))
            A=V.CA*self.v+(1-self.v)/4; B=(V.CB-1)*self.v-(1-self.v)/4
            hy=c*(B+A*tl/sh)/(2-c)
            hz=c*(B+A*sl/th)/(2-c)
            for p1, p2, (lo, hi) in V.vertices(c1, c2, min(1, sl/th, tl/sh), self.v, xmax, self.spread, e1, e2,hy,hz):
                poly = stable+fl(p1[0])*first+fl(p1[1])*vt(first)+fl(p2[0])*second+fl(p2[1])*vt(second)
                for price,coef,thresh,pp in [(s,11,hy,p1),(t,4,hz,p2)]:
                    if pp[0]+pp[1]*hi>thresh or pp[0]+pp[1]*lo>thresh:continue
                    fac=4/3*(2-self.c)*self.c*price
                    poly[1,coef]+=K3*fac*fl(thresh-pp[0]);poly[2,coef]-=K3*fac*fl(pp[1])
                    poly[1,14]+=fac*fl(thresh-pp[0]);poly[2,14]-=fac*fl(pp[1])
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

    def solve(self, tcap=1., bound=50., fix=None, verbose=True, iters=12):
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
            bounds[NV*k+4:NV*k+7] = [(0,bound)]*3
        bounds[self.iMU] = (-bound, 0); bounds[self.iNU] = (-bound, bound); bounds[self.iG] = (0, bound)
        bounds[self.iE] = (0, 1); bounds[self.iB] = (0, 1)
        if self.strategy == 'previous':
            bounds[self.iE] = (0, 0)
        if fix:
            for key, val in fix.items():
                ii = {'eta': self.iE, 'beta': self.iB, 'glob': self.iG}[key]
                bounds[ii] = (val, val)
        bounds.append((None, tcap))
        import highspy as hi
        model=hi.Highs()
        model.setOptionValue("output_flag",False)
        model.setOptionValue("primal_feasibility_tolerance",1.e-9)
        model.setOptionValue("dual_feasibility_tolerance",1.e-9)
        model.setOptionValue("threads",1)
        lo,up=np.array([(a if a is not None else -1.e20,b if b is not None else 1.e20) for a,b in bounds],float).T
        model.addVars(N+1,lo,up)
        model.changeColCost(N,-1.)
        model.addRow(-1.e20,1.,2,np.array([self.iE,self.iB],np.int32),np.ones(2))
        def add(M,nrm):
            M=sp.csr_matrix(M)
            d=M[:,N].toarray().ravel()
            A=sp.hstack([-M[:,:N],sp.csr_matrix(nrm[:,None])]).tocsr()
            A.eliminate_zeros()
            n=len(d)
            status=model.addRows(n,np.full(n,-1.e20),d,A.nnz,A.indptr,A.indices,A.data)
            assert status!=hi.HighsStatus.kError
        add(Rw,rnrm)
        act=np.zeros(len(nrm),bool)
        inds=np.arange(0,len(nrm),24)
        for it in range(100):
            add(Pm[inds],nrm[inds])
            act[inds]=True
            model.run()
            if model.getModelStatus()!=hi.HighsModelStatus.kOptimal:
                print('Failed',model.getModelStatus(),flush=True)
                return None
            x=np.asarray(model.getSolution().col_value)
            zz=np.r_[x[:N],1.]
            tt=x[-1]
            slack=(Pm@zz)/nrm-tt
            bad=np.flatnonzero((slack < -1e-8)&~act)
            if verbose:print('step',it,'t',round(tt,9),'active',act.sum(),'remaining',len(bad),'worst',round(slack.min(),9),'sec',round(time.time()-t0,2),flush=True)
            if not len(bad) or tt<0:break
            inds=bad[np.argsort(slack[bad])[:600]]
        self.z=zz[:N];self.t=tt
        return tt
    def export(self, scale=10**12, path=None):
        z = self.z
        def rnd(x):
            return int(round(x*scale))
        vals = []
        for k, nd in enumerate(self.active):
            row = [rnd(z[NV*k+q]) for q in range(NV)]
            row[4:] = [max(0, x) for x in row[4:]]
            vals.append(row)
        eta = F(int(np.floor(z[self.iE]*10**10)), 10**10) if self.strategy != 'previous' else F(0)
        beta = F(int(np.floor(z[self.iB]*10**10)), 10**10)
        eta = max(F(0), eta); beta = max(F(0), beta)
        d = {'v': str(self.v), 'v3': str(self.v3), 'ml': str(self.ml), 'mh': str(self.mh),
             'P': [str(x) for x in self.P], 'S': [str(x) for x in self.S], 'scale': scale,
             'values': vals, 'nodes': [list(n) for n in self.active],
             'moments': [min(0, rnd(z[self.iMU])), rnd(z[self.iNU])],
             'eta': str(eta), 'beta': str(beta), 'spread': self.spread, 'eigen': self.eigen,
             'omega': '0', 'strategy': self.strategy, 'global': str(F(max(0, rnd(z[self.iG])), scale)),
             'extra': self.extra, 'rot':os.environ.get('ROT','0.285'), 'float_margin': self.t}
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
    strat = sys.argv[5] if len(sys.argv) > 5 else 'adaptive'
    ns = int(sys.argv[6]) if len(sys.argv) > 6 else 6
    npg = int(sys.argv[7]) if len(sys.argv) > 7 else 8
    b = Band(v, v3, ml, mh, pgrid(npg), sgrid(ml, mh, v, ns), strategy=strat)
    t = b.solve()
    print('RESULT', v, v3, ml, mh, strat, ns, npg, 't=%.4e' % t if t is not None else 'infeasible', flush=True)
    if t is not None and t > 0 and len(sys.argv) > 8:
        b.export(path=sys.argv[8])
