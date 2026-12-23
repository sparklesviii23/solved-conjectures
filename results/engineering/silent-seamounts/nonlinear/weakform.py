"""Second harmonic of the tide over an axisymmetric seabed: solver B (weak form, spectral elements on the whole disc r < r1).

It does not use the characteristics, the marching or the inner modes of solver A.  The first-order field is also computed here.
Units and conventions as in harmonic.py.  The outer region is treated with harmonic.outside (needed only when waves of order one exist)."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from harmonic import PAIRS, flow, source, terms, state, modal, outside, Zs


def gll(p):
    """Gauss-Lobatto-Legendre nodes on [-1,1], weights, derivative matrix"""
    from numpy.polynomial import legendre as Lg
    c = np.zeros(p + 1); c[p] = 1; x = np.r_[-1, np.sort(Lg.legroots(Lg.legder(c)).real), 1]; L = Lg.legval(x, c); w = 2 / (p * (p + 1) * L ** 2)
    D = np.array([[L[i] / L[j] / (x[i] - x[j]) if i != j else 0. for j in range(p + 1)] for i in range(p + 1)]); D -= np.diag(D.sum(1))
    return x, w, D


class Weak:
    def __init__(s, par, bedfun, edges, p=10, q=20, nm=12):
        """bedfun(r) = depth, slope (t1 units); edges = radii of the elements from 0 to r1; q = vertical polynomial degree"""
        s.par, s.nm = par, nm; xi, wr, Dr = gll(p); eta, wv, Dv = gll(q); s.x = (eta + 1) / 2; s.w = wv / 2; s.Dx = 2 * Dv; s.p, s.q = p, q; s.r1 = edges[-1]
        s.el = []; s.H = float(bedfun(np.array([s.r1]))[0][0])
        for a, b in zip(edges[:-1], edges[1:]):
            r = a + (b - a) * (xi + 1) / 2; d, dd = bedfun(r); s.el.append((r, wr * (b - a) / 2, Dr * 2 / (b - a), d, dd))
        s.N = (len(s.el) * p + 1) * (q + 1)

    def ops(s, e, c=1.):
        r, wr, Dr, d, dd = s.el[e]; I = np.eye(s.q + 1); G = np.kron(Dr, I) - np.kron(np.diag(dd / d), s.x[:, None] * s.Dx); T = -np.kron(np.diag(c / d), s.Dx)
        ri = np.where(r > 0, 1 / np.where(r > 0, r, 1), 0.); return G, T, np.repeat(r, s.q + 1), np.repeat(ri, s.q + 1), np.kron(wr * r * d / c, s.w)

    def dofs(s, e): return np.arange(e * s.p * (s.q + 1), ((e + 1) * s.p + 1) * (s.q + 1))

    def matrix(s, m, F, c):
        """weak form for the azimuthal number m; F = f/frequency; c scales the vertical coordinate"""
        I, J, V = [], [], []
        for e in range(len(s.el)):
            G, T, r, ri, W = s.ops(e, c); GW = G.T * W; Q = GW * ri
            K = GW @ G - (T.T * W) @ T + np.diag(m * m * ri * ri * W) - m * F * (Q + Q.T); d = s.dofs(e); I.append(np.repeat(d, len(d))); J.append(np.tile(d, len(d))); V.append(K.ravel())
        # radiation condition at r1: flux variable = sum of (lam_n - m F/r1) P_n cos
        H = s.H / c; k = np.arange(1, s.nm + 1) * np.pi / H; Z, dZ = Zs('H1', m, k * s.r1); s.lam = np.r_[-abs(m) / s.r1, k * dZ / Z]
        C = np.cos(np.pi * np.outer(s.x, np.arange(s.nm + 1))) * s.w[:, None]; nrm = np.r_[1, 2 * np.ones(s.nm)]; Bd = s.r1 * H * ((C * nrm * s.lam) @ C.T - m * F / s.r1 * np.diag(s.w))
        d = s.dofs(len(s.el) - 1)[-(s.q + 1):]; I.append(np.repeat(d, s.q + 1)); J.append(np.tile(d, s.q + 1)); V.append(-Bd.ravel())
        A = sp.csc_matrix((np.concatenate(V).astype(complex), (np.concatenate(I), np.concatenate(J))), shape=(s.N, s.N)); s.edge = d
        free = np.arange(s.q + 1, s.N) if m else np.arange(s.N)               # p = 0 on the axis when m is not 0
        return A[free][:, free], free

    def solve(s, m, F, c, rhs):
        A, free = s.matrix(m, F, c); u = np.zeros(s.N, complex)
        if m == 0:                                                          # the constant is free: fix it with a rank-one term
            A = A + sp.csc_matrix(([1.], ([0], [0])), shape=A.shape)
        u[free] = splu(A, permc_spec='COLAMD').solve(rhs[free]); return u

    def first(s):
        """first-order fields for s = 1, -1 (unit tide at infinity)"""
        out = []
        for m in (1, -1):
            s.matrix(m, s.par.F, 1.); b = np.zeros(s.N, complex); b[s.edge] = 2 * s.r1 * s.H * s.w; u = s.solve(m, s.par.F, 1., b); P = u[s.edge]
            a = modal(s.x, s.w, s.nm, P); k = np.arange(1, s.nm + 1) * np.pi / s.H; h = Zs('H1', 1, k * s.r1)[0] * np.exp(1j * k * s.r1)
            out.append((u, dict(tide=np.array([1, s.r1 * (a[0] - s.r1)]), wave=a[1:] / h)))
        return out

    def second(s, fst, lamb=True, npair=6):
        par = s.par; res = []; lin = [f[1] for f in fst]; H2 = s.H / par.c; rhs = np.zeros((3, s.N), complex)
        for e in range(len(s.el)):
            G, T, r, ri, W = s.ops(e); fl = {}; ok = r > 0; rr = np.where(ok, r, 1.); d = s.dofs(e); W2 = W / par.c
            for sg, (u, _) in zip((1, -1), fst):
                P = u[d]; A, B = G @ P, T @ P; fl[sg] = flow(par, sg, rr, P, A, B, G @ A, T @ A, G @ B, T @ B)
            for q, (a, b) in enumerate(PAIRS):
                m = a + b; N, Mt, S = terms(par, m, source(a, fl[a], b, fl[b], rr, lamb)); N, Mt, S = [np.where(ok, z, 0) for z in (N, Mt, S)]
                Mr = N - 1j * par.F2 * Mt
                rhs[q, d] += -(G.T @ (W2 * N) - 1j * m * (Mt - 1j * par.F2 * Mr) * W2 * ri - par.c * T.T @ (W2 * S))
        out = outside(par, s.r1, s.H, lin, s.x, s.w, s.nm, npair, lamb); k = np.r_[0, np.arange(1, s.nm + 1) * np.pi / H2]; C = np.cos(np.pi * np.outer(s.x, np.arange(s.nm + 1))) * s.w[:, None]
        for q, (a, b) in enumerate(PAIRS):
            m = a + b; dP, dA, Iin, Iout = out[q]; s.matrix(m, par.F2, par.c); H1, A1 = state(par, m, s.r1, H2, s.nm, 'H1'); ph = np.exp(1j * k * s.r1)
            # in the moving frame: rA'_n = (A1/H1) P'_n - Iin/H1 ; A' = A + dA, P' = P + dP
            pd, ad = modal(s.x, s.w, s.nm, dP), modal(s.x, s.w, s.nm, dA); extra = (A1[0] / H1[0]) * pd / s.r1 - ad - Iin / (H1[0] * ph * s.r1); extra[0] = extra[0] if m else 0
            b_ = rhs[q].copy(); b_[s.edge] += s.r1 * H2 * (C @ extra)
            u = s.solve(m, par.F2, par.c, b_); Pn = modal(s.x, s.w, s.nm, u[s.edge]); an = (s.lam - m * par.F2 / s.r1) * Pn + extra
            yp, ya = Pn + pd, s.r1 * (an + ad); P2, A2 = state(par, m, s.r1, H2, s.nm, 'H2'); amp = ((P2[0] * ya - yp * A2[0]) / ph + Iout) * np.pi / 4j; amp[0] = 0
            res.append(dict(m=m, amp=amp, u=u))
        return res
