"""Independent check: spectral elements in (r, z) for the angular mode n over an axisymmetric bed that is flat in rings. No mode matching is used inside.
phase_fem: tan(delta). index: number of negative directions of a(w) on V_n = {w : w_0(r) = 0 outside the structure}. identity: a(w) against -int_{D+} |grad U|^2."""
import warnings; warnings.filterwarnings('ignore', category=RuntimeWarning)
import numpy as np, scipy.linalg as sl, scipy.sparse as sp, scipy.sparse.linalg as spl
from scipy.special import jv, yv, kve, jvp, yvp
from scipy.optimize import brentq
def gll(p):
    from numpy.polynomial import legendre as L
    c = np.zeros(p+1); c[p] = 1; x = np.r_[-1, np.sort(L.legroots(L.legder(c)).real), 1]; w = 2/(p*(p+1)*L.legval(x, c)**2)
    d = np.zeros((p+1, p+1)); b = np.array([np.prod(x[i]-np.delete(x, i)) for i in range(p+1)])
    for i in range(p+1):
        for j in range(p+1):
            if i != j: d[i, j] = b[i]/b[j]/(x[i]-x[j])
    d -= np.diag(d.sum(1)); return x, w, d
def graded(a, b, k, side, q=.25):
    """break points on [a, b], graded to one end"""
    s = np.r_[0, q**np.arange(k-1, -1, -1)]; s = s if side == 'a' else 1-s[::-1]; return a+(b-a)*s
class Fem:
    def __init__(s, rings, h, K, n, L=2., p=6, lev=4):
        """rings = [(r1, h1), (r2, h2), ...]: depth h1 for r < r1, h2 for r1 < r < r2, ...; depth h outside the last radius R. The domain ends at R+L"""
        s.rings, s.h, s.K, s.n, s.L = rings, h, K, n, L; x, w, d = gll(p); rj = [0.]+[q for q, _ in rings]; s.R = R = rj[-1]; dep = [q for _, q in rings]+[h]
        rb = [0.]
        for j in range(len(rings)):
            a, b = rj[j], rj[j+1]; rb += list(graded(a, b, lev, 'b')[1:]) if j == 0 else list(graded(a, (a+b)/2, lev, 'a')[1:])+list(graded((a+b)/2, b, lev, 'b')[1:])
        rb = np.array(rb+list(graded(R, R+L, lev, 'a')[1:])); lv = sorted(set(-q for q in dep)); zz = [lv[0]]
        for a, b in zip(lv[:-1], lv[1:]): zz += list(graded(a, (a+b)/2, lev, 'a')[1:])+list(graded((a+b)/2, b, lev, 'b')[1:])
        zz = np.array(zz+list(graded(lv[-1], 0, lev, 'a')[1:])); s.dep = lambda q: dep[int(np.searchsorted(rj[1:], q))]
        key = {}; I, J, V, X = [], [], [], []; F = []
        def dof(r, z):
            k = (round(r, 13), round(z, 13))
            if k not in key: key[k] = len(X); X.append((r, z))
            return key[k]
        s.quad = []
        for i in range(len(rb)-1):
            for j in range(len(zz)-1):
                if zz[j+1] <= -s.dep((rb[i]+rb[i+1])/2)+1e-12: continue
                a, b, c, e = rb[i], rb[i+1], zz[j], zz[j+1]; R = a+(b-a)*(x+1)/2; Z = c+(e-c)*(x+1)/2; jr, jz = (b-a)/2, (e-c)/2
                D = np.array([[dof(r, z) for z in Z] for r in R]); W = np.outer(w*jr*R, w*jz); q = p+1
                Dr = np.einsum('ik,jl->ijkl', d/jr, np.eye(q)).reshape(q*q, q*q); Dz = np.einsum('ik,jl->ijkl', np.eye(q), d/jz).reshape(q*q, q*q); Wf = W.ravel()
                Rf = np.repeat(R, q); m = np.where(Rf > 0, Wf*n*n/np.maximum(Rf, 1e-300)**2, 0)
                A = Dr.T@(Wf[:, None]*Dr)+Dz.T@(Wf[:, None]*Dz)+np.diag(m); f = D.ravel(); I.append(np.repeat(f, q*q)); J.append(np.tile(f, q*q)); V.append(A.ravel())
                if e > -1e-13: F.append((D[:, -1], w*jr*R))
        N = len(X); s.X = np.array(X); A = sp.coo_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), (N, N)).tocsr(); m = np.zeros(N)
        for f, v in F: np.add.at(m, f, v)
        s.A = (A-K*sp.diags(m)).tocsr(); s.F = m; s.zz = zz; s.pw = (x, w); s.axis = np.where(s.X[:, 0] == 0)[0] if n else np.array([], int)
        k = lambda y: y*np.tanh(y*h)-K; s.k0 = brentq(k, 1e-12, 10*(K+1/h))
    def column(s, r):
        """dofs of the full water column at radius r (r >= R, -h < z < 0) and the quadrature weights in z"""
        i = np.where((abs(s.X[:, 0]-r) < 1e-12) & (s.X[:, 1] > -s.h-1e-12))[0]; i = i[np.argsort(s.X[i, 1])]; z = s.X[i, 1]; x, w = s.pw; W = np.zeros(len(i))
        for a, b in zip(s.zz[:-1], s.zz[1:]):
            if a < -s.h-1e-12: continue
            j = np.where((z >= a-1e-13) & (z <= b+1e-13))[0]; W[j] += w*(b-a)/2
        return i, z, W
    def modes(s, z, W):
        """vertical modes of the discrete column: exactly orthogonal, eigenvalues -k0^2 < 0 < k1^2 < ..."""
        x, w, d = gll(len(s.pw[0])-1); A = np.zeros((len(z), len(z)))
        for a, b in zip(s.zz[:-1], s.zz[1:]):
            if a < -s.h-1e-12: continue
            j = np.where((z >= a-1e-13) & (z <= b+1e-13))[0]; A[np.ix_(j, j)] += d.T@(w[:, None]*d)*2/(b-a)
        A[-1, -1] -= s.K; q = np.sqrt(W); l, g = np.linalg.eigh(A/q[:, None]/q[None, :]); g = g/q[:, None]; return l, g*np.sign(g[-1])
    def tan(s):
        """tan(delta): evanescent modes by their exact radial decay, propagating mode by its flux"""
        R = s.R+s.L; i, z, W = s.column(R); N = len(s.X); l, g = s.modes(z, W); f0 = g[:, 0]; B = np.zeros((len(i), len(i)))
        for m in range(1, len(i)): k = np.sqrt(l[m]); q = k*(kve(s.n+1, k*R)/kve(s.n, k*R)-s.n/(k*R)); B += q*R*np.outer(W*g[:, m], W*g[:, m])
        A = s.A+sp.coo_matrix((B.ravel(), (np.repeat(i, len(i)), np.tile(i, len(i)))), (N, N)).tocsr(); free = np.setdiff1d(np.arange(N), s.axis)
        # flux of mode 0 through r = R is q: A u = q R (W f0); u0(R) = <u, f0>
        b = np.zeros(N); b[i] = R*W*f0; u = np.zeros(N); u[free] = spl.spsolve(A[free][:, free].tocsc(), b[free]); u0 = (W*f0*u[i]).sum()       # u0(R) for unit u0'(R)
        x = s.k0*R; tau = (jv(s.n, x)-u0*s.k0*jvp(s.n, x))/(yv(s.n, x)-u0*s.k0*yvp(s.n, x)); s.u = u*(jv(s.n, x)-tau*yv(s.n, x))/u0; s.f0 = f0; return tau
    def basis(s):
        """basis of V_n: for r >= R each column is orthogonal to cosh k0(z+h)"""
        N = len(s.X); rs = np.unique(np.round(s.X[:, 0], 12)); cols, rows, vals, c = [], [], [], 0; used = np.zeros(N, bool); used[s.axis] = 1
        for r in rs[rs >= s.R-1e-12]:
            i, z, W = s.column(r); v = W*s.modes(z, W)[1][:, 0]; Q = sl.null_space(v[None, :]/np.linalg.norm(v)); used[i] = 1
            rows.append(np.repeat(i, Q.shape[1])); cols.append(np.tile(c+np.arange(Q.shape[1]), len(i))); vals.append(Q.ravel()); c += Q.shape[1]
        j = np.where(~used)[0]; rows.append(j); cols.append(c+np.arange(len(j))); vals.append(np.ones(len(j))); c += len(j)
        return sp.coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), (N, c)).tocsr()
    def index(s, dense=False):
        """number of negative directions of a on V_n: inertia from a symmetric sparse factorization (or from all eigenvalues)"""
        B = s.basis(); M = (B.T@s.A@B).tocsc()
        if dense: return int((np.linalg.eigvalsh(M.toarray()) < 0).sum())
        lu = spl.splu(M, permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0., options=dict(SymmetricMode=True)); assert (lu.perm_r == lu.perm_c).all(); return int((lu.U.diagonal() < 0).sum())
    def identity(s):
        """at a transparent parameter: a(w) and int_{D-} |grad U|^2 - int_{D+} |grad U|^2, U = J_n(k0 r) cosh k0(z+h) with the scale of s.u"""
        U = jv(s.n, s.k0*s.X[:, 0])*np.cosh(s.k0*(s.X[:, 1]+s.h)); i, z, W = s.column(s.R+s.L); c = np.sqrt((W*np.cosh(s.k0*(z+s.h))**2).sum()); w = s.u*c-U
        x, g = np.polynomial.legendre.leggauss(60); k = s.k0; tot = 0; a = 0.
        for b, t in s.rings:
            r = a+(b-a)*(x+1)/2; gr = g*(b-a)/2; d = s.h-t; z = d*(x+1)/2; gz = g*d/2; C = (gz*np.cosh(k*z)**2).sum(); Sg = (gz*np.sinh(k*z)**2).sum()       # signed: d < 0 for a trench
            tot -= (gr*r*((k*jvp(s.n, k*r))**2+(s.n*jv(s.n, k*r)/r)**2)).sum()*C+(gr*r*(k*jv(s.n, k*r))**2).sum()*Sg; a = b
        return w@(s.A@w), tot
