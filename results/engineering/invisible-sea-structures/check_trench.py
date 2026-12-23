"""Test of the edge-balance theorem (OPEN_CASES.md, Result B).

Axisymmetric body above an axisymmetric trench, both with thickness ~ d^p at the
common edge r = R (d = R - r).  For the angular mode n, U = J_n(k0 r) cosh k0(z+h).
w is computed with high-order finite elements on a mesh with a slit for the body.
Transparency to the mode needs  Pi_n = R(U) - a(w) = 0  (equations (3) and (4)).

For large n the mode concentrates at the edge.  The estimates in the proof
suggest that for 1 < p < 3 the ratio trench/body at which Pi_n = 0 tends to
cosh^2 k0(b0+h), and that a(w)/R(U) tends to 0 for every other fixed ratio.
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.special import jv, jvp

H0, K0, RAD, B0 = 1.0, 1.0, 1.0, -0.5
KK = K0*np.tanh(K0*H0)
TARGET = np.cosh(K0*(B0+H0))**2


def lagrange(q, x):
    """values and derivatives of the Lagrange basis on Gauss-Lobatto nodes, at x"""
    P = np.polynomial.legendre.Legendre.basis(q)
    nodes = np.concatenate([[-1.], np.sort(P.deriv().roots().real), [1.]])
    V = np.polynomial.legendre.legvander(nodes, q)
    C = np.linalg.inv(V)
    L = np.polynomial.legendre.legvander(x, q)@C
    D = np.stack([np.polynomial.legendre.Legendre.basis(j).deriv()(x) if j else 0*x for j in range(q+1)], 1)@C
    return nodes, L, D


def graded(a, b, levels, end, f=0.3):
    """break points on [a, b], geometric towards 'end' (a or b)"""
    t = np.concatenate([[0.], f**np.arange(levels, -1, -1.)])
    return a+(b-a)*t if end == 'a' else (b-(b-a)*t)[::-1]


def solve(n, p, amp, ratio, levels=9, q=6, L=2.5):
    """returns R(U), a(w), S = int d^p |grad H|^2"""
    def beta(r):   # body thickness and derivative
        s = np.clip(1-(r/RAD)**2, 0, None)
        return amp*s**p, np.where(s > 0, -2*r/RAD**2*amp*p*np.where(s > 0, s, 1)**(p-1), 0)
    # radial break points, uniform part + grading to the edge from both sides
    ri = np.concatenate([[0, .3, .5], graded(.65, RAD, levels, 'b')])
    ro = np.concatenate([graded(RAD, RAD+.5, levels, 'a')[1:], np.linspace(RAD+.5, RAD+L, 5)[1:]])
    rb = np.concatenate([ri, ro]); ni = len(ri)-1
    sl = np.unique(np.concatenate([graded(0, .5, 4, 'a'), graded(.5, 1, levels, 'b')]))      # lower layer, graded to the bed and to the body
    su = graded(0, 1, levels, 'a')                                          # upper layer, graded to the body
    nodes, Lq, Dq = lagrange(q, np.polynomial.legendre.leggauss(q+3)[0]); gw = np.polynomial.legendre.leggauss(q+3)[1]; gx = np.polynomial.legendre.leggauss(q+3)[0]
    nr = q*(len(rb)-1)+1; nl = q*(len(sl)-1)+1; nu = q*(len(su)-1)+1
    # numbering: lower layer rows 0..nl-1, upper rows nl..nl+nu-1; upper row 0 = lower row nl-1 for r >= R
    ids = np.arange(nr*(nl+nu)).reshape(nr, nl+nu)
    ids[q*ni:, nl] = ids[q*ni:, nl-1]
    rows, cols, vals = [], [], []; N = nr*(nl+nu); rhs = np.zeros(N); RU = 0.; S = 0.
    k = K0; U = lambda r, z: jv(n, k*r)*np.cosh(k*(z+H0)); Ur = lambda r, z: k*jvp(n, k*r)*np.cosh(k*(z+H0)); Uz = lambda r, z: jv(n, k*r)*k*np.sinh(k*(z+H0))
    for i in range(len(rb)-1):
        hr = (rb[i+1]-rb[i])/2; r = rb[i]+hr*(gx+1); be, db = beta(r)
        bot, dbot = -H0-ratio*be, -ratio*db; lo, dlo = B0-be/2, -db/2; up, dup = B0+be/2, db/2
        wr = gw*hr*r
        for layer, (sb, z0, dz0, z1, dz1, off) in enumerate([(sl, bot, dbot, lo, dlo, 0), (su, up, dup, 0*r, 0*r, nl)]):
            for j in range(len(sb)-1):
                hs = (sb[j+1]-sb[j])/2; s = sb[j]+hs*(gx+1)
                Hz = (z1-z0)[:, None]*np.ones(len(s)); zr = (dz0[:, None]+(dz1-dz0)[:, None]*s)
                W = (wr[:, None]*gw*hs*Hz).ravel()
                fs = np.einsum('ai,bj->abij', Lq, Dq/hs).reshape(len(W), -1); fr = np.einsum('ai,bj->abij', Dq/hr, Lq).reshape(len(W), -1); f0 = np.einsum('ai,bj->abij', Lq, Lq).reshape(len(W), -1)
                gz = fs/Hz.ravel()[:, None]; gr = fr-zr.ravel()[:, None]*gz
                rr = np.repeat(r, len(s))
                M = gr.T@(W[:, None]*gr)+gz.T@(W[:, None]*gz)+f0.T@((W*n*n/rr**2)[:, None]*f0)
                e = ids[i*q:(i+1)*q+1, off+j*q:off+(j+1)*q+1].ravel()
                rows.append(np.repeat(e, len(e))); cols.append(np.tile(e, len(e))); vals.append(M.ravel())
        er = np.arange(i*q, (i+1)*q+1)
        e = ids[er, nl+nu-1]; M = -KK*Lq.T@(wr[:, None]*Lq); rows.append(np.repeat(e, len(e))); cols.append(np.tile(e, len(e))); vals.append(M.ravel())
        if i < ni:      # fluxes d_n U on bed, lower and upper face of the body
            for e, z, flux in [(ids[er, 0], bot, -(-dbot*Ur(r, bot)+Uz(r, bot))), (ids[er, nl-1], lo, Uz(r, lo)-dlo*Ur(r, lo)), (ids[er, nl], up, dup*Ur(r, up)-Uz(r, up))]:
                np.add.at(rhs, e, -Lq.T@(wr*flux)); RU += (wr*flux*U(r, z)).sum()
            d = 1-(r/RAD)**2; S += (wr*d**p*((k*jvp(n, k*r))**2+(n*jv(n, k*r)/r)**2)).sum()
    A = sp.coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), (N, N)).tocsr()
    fixed = np.zeros(N, bool); fixed[ids[0]] = True; fixed[ids[-1]] = True
    used = np.zeros(N, bool); used[ids.ravel()] = True; free = np.where(used & ~fixed)[0]
    w = np.zeros(N); w[free] = spl.spsolve(A[free][:, free].tocsc(), rhs[free])
    return RU, w@(A@w), S


def direct_R(n, p, amp, ratio):
    """R(U) = int_{D-}|grad U|^2 - int_{D+}|grad U|^2 as volume integrals, independent of the fluxes"""
    x, g = np.polynomial.legendre.leggauss(200); r = (x+1)/2*RAD; g = g/2*RAD; t, gt = np.polynomial.legendre.leggauss(20)
    be = amp*(1-(r/RAD)**2)**p; tot = 0
    G = (K0*jvp(n, K0*r))**2+(n*jv(n, K0*r)/r)**2; J = K0**2*jv(n, K0*r)**2
    for sign, a, c in [(1, -H0-ratio*be, -H0+0*be), (-1, B0-be/2, B0+be/2)]:
        z = a[:, None]+(c-a)[:, None]*(t+1)/2; W = (c-a)[:, None]*gt/2
        tot += sign*(g*r*(G*(W*np.cosh(K0*(z+H0))**2).sum(1)+J*(W*np.sinh(K0*(z+H0))**2).sum(1))).sum()
    return tot


def root(n, p, amp, **kw):
    """ratio trench/body with Pi_n = 0 (secant)"""
    f = lambda x: (lambda t: (t[0]-t[1])/t[2])(solve(n, p, amp, x, **kw))
    a, b = TARGET, TARGET*1.2; fa, fb = f(a), f(b)
    for _ in range(12):
        c = b-fb*(b-a)/(fb-fa); a, fa, b = b, fb, c; fb = f(b)
        if abs(b-a) < 1e-8: break
    return b


def row(args):
    n, p, amp = args
    R1, a1, _ = solve(n, p, amp, 2.); R2, a2, S2 = solve(n, p, amp, 1.1)
    return a1/R1, (R2-a2)/S2, root(n, p, amp)


if __name__ == '__main__':
    from multiprocessing import Pool
    a = solve(6, 2., .1, 1.5); b = solve(6, 2., .1, 1.5, levels=12, q=8, L=4.); d = direct_R(6, 2., .1, 1.5)
    print('mesh check: relative change of R %.1e, of a(w) %.1e; R as volume integral %.1e' % (abs(a[0]/b[0]-1), abs(a[1]/b[1]-1), abs(d/b[0]-1)))
    fine = [(solve(80, p, .1, 2.), solve(80, p, .1, 2., levels=11, q=8)) for p in (1.5, 1.)]
    err80 = max(abs(x[1]/y[1]-1) for x, y in fine); print('mesh check at n = 80: relative change of a(w) %.1e' % err80)
    print('target ratio cosh^2 k0(b0+h) = %.5f' % TARGET)
    ps, ns = [1.5, 2., 2.5, 1., 4.], [2, 5, 10, 20, 40, 80]
    jobs = [(n, p, .1) for p in ps for n in ns]
    with Pool(4) as pool: out = dict(zip(jobs, pool.map(row, jobs[::-1], chunksize=1)[::-1]))
    for p in ps:
        print('p = %.1f %s' % (p, '' if 1 < p < 3 else '(control, outside the theorem)'))
        for n in ns: print('  n=%3d  ratio 2.0: a(w)/R=%9.5f   ratio 1.1: Pi/S=%9.2e   root=%9.5f' % ((n,)+out[n, p, .1]))
    ok = err80 < 1e-3 and abs(a[1]/b[1]-1) < 1e-4 and abs(d/b[0]-1) < 1e-10
    for p in ps[:3]:
        r = [out[n, p, .1][2]-TARGET for n in ns]; ok &= all(x > y > 0 for x, y in zip(r, r[1:]))
        # the estimates in the proof (factors s^(p-1) and s^(3-p), s ~ 1/n) suggest at least this rate of decay
        rate, want = np.log2(r[-2]/r[-1]), min(p-1, 3-p); ok &= rate > want-.1; print('p = %.1f: root - target decays as n^-%.2f (expected about n^-%.2f or faster)' % (p, rate, want))
        ok &= all(out[n, p, .1][1] < 0 for n in ns) and out[80, p, .1][0] < .2
    ok &= out[80, 1., .1][2] > out[10, 1., .1][2] > TARGET+.3 and out[80, 4., .1][2] > out[20, 4., .1][2]
    print('PASS' if ok else 'FAIL'); sys.exit(not ok)
