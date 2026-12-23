"""Test of Result H (wedge-shaped edges, OPEN_CASES.md).

Model: domain z > -g s_+ (s = distance into the structure), U = exp(-s) exp(i y), i.e. -Lap + 1 in the (s,z) plane.
q(g) = g/2 - E(g), E = energy of the local field.  Trench of slope g: q(g).  Symmetric body wedge of total slope beta: -2 q(-beta/2).
Balance at the edge:  q(gamma) = -2 cosh^2 k0(b0+h) q(-beta/2).  The critical ratio gamma/beta must agree with the limit n -> infinity
of the full axisymmetric water-wave problem (check_trench.py with p = 1), which does not use the model."""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from multiprocessing import Pool
from scipy.optimize import brentq
from check_trench import lagrange, graded, root, TARGET


def q(g, levels=9, o=6, L=9.):
    """mapped tensor elements graded to the corner; a trench (g > 0) has its own layer -g s < z < 0, graded to the opening z = 0"""
    lv = levels+int(np.ceil(np.log(max(g, 1))/np.log(1/.3)))      # the opening is resolved down to lengths of order 1/g
    sb = np.concatenate([[-L, -5, -3], -graded(0, 1.5, lv, 'a')[::-1], graded(0, 1.5, lv, 'a')[1:], [3, 5, 7, L+3]])
    x, w = np.polynomial.legendre.leggauss(o+3); _, Lq, Dq = lagrange(o, x)
    up = np.concatenate([graded(0, 1.5, levels, 'a'), [3, 5, L]])/L; low = graded(0, 1, levels+4+int(np.ceil(np.log(max(g, 1))/np.log(1/.3))), 'a')
    n1, nu, nl = o*(len(sb)-1)+1, o*(len(up)-1)+1, o*(len(low)-1)+1; ids = np.arange(n1*(nu+nl)).reshape(n1, nu+nl); ids[:, nu] = ids[:, 0]
    i0 = o*int(np.argmin(abs(sb))); ids[i0, nu:] = ids[i0, 0]       # the lower layer closes at the corner
    R, C, V = [], [], []; F = np.zeros(n1*(nu+nl)); R0 = 0.; cut = min(g, 0.)
    for i in range(len(sb)-1):
        hs = (sb[i+1]-sb[i])/2; s = sb[i]+hs*(x+1); ins = s[0] > 0
        layers = [(up, 0, -cut*s*ins, -cut*ins, L+0*s, 0.)]+([(low, nu, 0*s, 0., -g*s, -g)] if ins and g > 0 else [])
        for tb, off, z0, d0, z1, d1 in layers:
            H, dH = z1-z0, d1-d0
            for j in range(len(tb)-1):
                hz = (tb[j+1]-tb[j])/2; t = tb[j]+hz*(x+1); W = abs(w[:, None]*hs*w*hz*H[:, None]).ravel()
                f = np.einsum('ai,bj->abij', Lq, Lq).reshape(len(W), -1); ft = np.einsum('ai,bj->abij', Lq, Dq/hz).reshape(len(W), -1); fs = np.einsum('ai,bj->abij', Dq/hs, Lq).reshape(len(W), -1)
                gz = ft/np.repeat(H, len(t))[:, None]; gs = fs-(d0+dH*np.tile(t, len(s)))[:, None]*gz
                M = gs.T@(W[:, None]*gs)+gz.T@(W[:, None]*gz)+f.T@(W[:, None]*f); e = ids[i*o:(i+1)*o+1, off+j*o:off+(j+1)*o+1].ravel()
                
                if off:     # trench: load of the continuation Y = exp(-s+sqrt2 z); q = |Y|^2 - E' has no cancellation for large g
                    zz = (z0[:, None]+H[:, None]*t).ravel(); Y = np.exp(-np.repeat(s, len(t))+2**.5*zz); np.add.at(F, e, -((gs*(-Y*W)[:, None]).sum(0)+(gz*(2**.5*Y*W)[:, None]).sum(0)+(f*(Y*W)[:, None]).sum(0))); R0 += (4*Y*Y*W).sum()
                R.append(np.repeat(e, len(e))); C.append(np.tile(e, len(e))); V.append(M.ravel())
        # solid boundary z = -g s: d_nU dl = -g dU/ds ds = g exp(-s) ds, load -int v d_nU dl
        if ins and g < 0: np.add.at(F, ids[i*o:(i+1)*o+1, 0], -Lq.T@(w*hs*g*np.exp(-s)))
    A = sp.coo_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))), (len(F), len(F))).tocsr(); u = np.unique(np.concatenate(R)); v = np.zeros(len(F))
    # rescaled solve with refinement; E = 2 v.F - v.A v has only a second-order error
    B = A[u][:, u].tocsc(); d = 1/np.sqrt(B.diagonal()); Dg = sp.diags(d); lu = spl.splu((Dg@B@Dg).tocsc()); y = d*lu.solve(d*F[u])
    for _ in range(3): y = y+d*lu.solve(d*(F[u]-B@y))
    v[u] = y
    return (R0 if g > 0 else g/2)-(2*v@F-v@(A@v))


def critical(args):
    """critical ratio gamma/beta"""
    beta, C2 = args; rhs = -2*C2*q(-beta/2); f = lambda g: q(g)-rhs
    return brentq(f, .5*beta, 200., xtol=1e-6, rtol=1e-6)/beta if f(200.) > 0 else np.inf


def job(a): return {'q': lambda: q(*a[1:]), 'crit': lambda: critical(a[1:]), 'full': lambda: root(a[1], 1., a[2])}[a[0]]()


if __name__ == '__main__':
    amps, ns, gs = [.05, .1, .2], [20, 40, 80], [-1, -.5, -.1, .1, .5, 1, 2, 5, 10, 40, 200, 1000]
    betas = [.45, .5, .55, .6]
    jobs = [('full', n, a) for a in amps for n in ns]+[('crit', 2*a, TARGET) for a in amps]+[('q', g, 9, 8, 9.) for g in gs]+[('q', g, 10, 8, 12.) for g in gs]+[('q', -b/2) for b in betas]
    with Pool(4) as pool: out = dict(zip(jobs, pool.map(job, jobs, chunksize=1)))
    v = [out['q', g, 9, 8, 9.] for g in gs]; err = max(abs(out['q', g, 9, 8, 9.]-out['q', g, 10, 8, 12.]) for g in gs)
    print('q(g):', '  '.join('%g: %.5f' % y for y in zip(gs, v)), '  largest change on a second mesh %.1e' % err)
    ok = err < 1e-4 and all(b > a for a, b in zip(v, v[1:])) and v[-1] < 2**-.5
    for a in amps:
        r = [out['full', n, a] for n in ns]; m = out['crit', 2*a, TARGET]; x = 2*r[2]-r[1]; ok &= abs(x/m-1) < .01 and abs(r[2]/m-1) < abs(r[0]/m-1)+2e-3
        print('beta=%.1f  gamma/beta: full problem n=%s: %s  extrapolated %.4f   model %.4f' % (2*a, ns, ' '.join('%.5f' % y for y in r), x, m))
    print('2 cosh^2 |q(-beta/2)| for beta = %s: %s; no trench balances the body if this is above sup q = %.4f' % (betas, ' '.join('%.4f' % (-2*TARGET*out['q', -b/2]) for b in betas), v[-1]))
    print('PASS' if ok else 'FAIL'); sys.exit(not ok)
