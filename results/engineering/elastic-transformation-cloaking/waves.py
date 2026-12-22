"""Elastic waves (plane strain) on a three-lobed cavity with a free cloak that contains rotors.  Finite elements of degree 4.
The physical body and the virtual body have different meshes, so agreement is a true test.  waves.py: short test; waves.py sweep: data for the figure."""
import sys, numpy as np, scipy.sparse as sps, scipy.sparse.linalg as sla
LAM, MU, P, DELTA = 1., 1., 4, .1                                     # density 1; the virtual hole is DELTA times the cavity
rc = lambda f: .38+.09*np.cos(3*f); drc = lambda f: -.27*np.sin(3*f)
E2G = np.array([[1., 0, 0, 0], [0, 0, .5, -1], [0, 0, .5, 1], [0, 1, 0, 0]])         # columns e11, e22, 2 e12, phi
G2E = np.linalg.inv(E2G)
xi = -np.cos(np.pi*np.arange(P+1)/P); gx, gw = np.polynomial.legendre.leggauss(P+2)
def lag(x):
    L = np.ones((len(x), P+1)); D = np.zeros((len(x), P+1))
    for a in range(P+1):
        o = [b for b in range(P+1) if b != a]; den = np.prod([xi[a]-xi[b] for b in o]); L[:, a] = np.prod([x-xi[b] for b in o], axis=0)/den
        D[:, a] = sum(np.prod([x-xi[b] for b in o if b != c], axis=0) for c in o)/den
    return L, D
LQ, DQ = lag(gx)
def ideal(M, J):                                                      # matrix of 2Q in the variables (e11, e22, 2 e12, phi)
    B = np.zeros(M.shape[:-2]+(4, 2, 2)); I = np.eye(2)
    for i in range(2):
        for j in range(2): B[..., 2*i+j, i, :] = M[..., j, :]
    S = (B+np.swapaxes(B, -1, -2))/2; tr = np.trace(S, axis1=-2, axis2=-1); C = J[..., None, None]*(LAM*tr[..., :, None]*tr[..., None, :]+2*MU*np.einsum('...aij,...bij->...ab', S, S))
    return E2G.T@C@E2G
class Body:
    def __init__(s, kind, nc, no, nf):
        s.kind, s.no, s.nf = kind, no, nf; ne = nc+no; s.nr = ne*P+1; s.nt = nf*P; beta = {'physical': 3., 'virtual': 3.5}[kind]
        ed = np.concatenate([np.linspace(0, 1, nc+1), 1+np.linspace(0, 1, no+1)[1:]]); dr = np.diff(ed); df = 2*np.pi/nf
        s1 = ed[:-1, None]+dr[:, None]*(gx+1)/2; f1 = df*(np.arange(nf)[:, None]+(gx+1)/2)
        S, Fi = s1[:, None, :, None], f1[None, :, None, :]; S, Fi = np.broadcast_arrays(S, Fi); inn = S < 1
        h, dh = (rc(Fi), drc(Fi)) if kind == 'physical' else (DELTA*rc(Fi), DELTA*drc(Fi)); g = np.expm1(beta*S)/np.expm1(beta); dg = beta*np.exp(beta*S)/np.expm1(beta)
        r = np.where(inn, h+(1-h)*g, S); rs = np.where(inn, (1-h)*dg, 1.); rf = np.where(inn, dh*(1-g), 0.); c, n = np.cos(Fi), np.sin(Fi)
        s.w = r*rs*(dr[:, None, None, None]/2)*(df/2)*gw[None, None, :, None]*gw[None, None, None, :]
        fr, ff = np.einsum('qa,pb->qpab', DQ, LQ), np.einsum('qa,pb->qpab', LQ, DQ); a = 2/dr[:, None, None, None]; ds = a[..., None, None]*fr; dp = 2/df*ff      # derivatives in s and angle
        d_r = ds/rs[..., None, None]; d_f = (dp-(rf/rs)[..., None, None]*ds)/r[..., None, None]
        s.gr = np.stack([d_r*c[..., None, None]-d_f*n[..., None, None], d_r*n[..., None, None]+d_f*c[..., None, None]], -1).reshape(ne, nf, P+2, P+2, (P+1)**2, 2)
        s.N = np.einsum('qa,pb->qpab', LQ, LQ).reshape(P+2, P+2, -1); ir = (np.arange(ne)[:, None]*P+np.arange(P+1)); it = (np.arange(nf)[:, None]*P+np.arange(P+1)) % s.nt
        s.id = (ir[:, None, :, None]*s.nt+it[None, :, None, :]).reshape(ne, nf, -1); s.n = s.nr*s.nt; C = np.zeros((4, 4))
        q0 = ideal(np.eye(2), np.array(1.)); s.Q = np.broadcast_to(q0, S.shape+(4, 4)).copy(); s.rho = np.ones(S.shape); s.k = np.zeros(S.shape); s.inn = inn & (kind == 'physical')
        if kind == 'physical':
            hh, dhh, R, dR = DELTA*rc(Fi), DELTA*drc(Fi), rc(Fi), drc(Fi); q = (1-hh)/(1-R); eta = hh+(r-R)*q; ef = dhh-dR*q+(r-R)*(-dhh*(1-R)+(1-hh)*dR)/(1-R)**2
            er = np.stack([c, n], -1); et = np.stack([-n, c], -1); o = lambda u, v: u[..., :, None]*v[..., None, :]; F = q[..., None, None]*o(er, er)+(ef/r)[..., None, None]*o(er, et)+(eta/r)[..., None, None]*o(et, et)
            J = np.linalg.det(F); Q = ideal(np.linalg.inv(F), J); s.Q[inn] = Q[inn]; s.rho[inn] = J[inn]; s.k[inn] = Q[inn][:, 3, 3]
        s.el = {}
    def solve(s, om, X=None, x0=None, bare=False):
        """X, x0: dynamic inertia of the rotors at this frequency and its design value, both divided by the local stiffness k.  X None: ideal material."""
        Q, rho = s.Q.copy(), s.rho
        if bare: Q[s.inn] = ideal(np.eye(2), np.array(1.)); rho = np.ones_like(rho)
        elif X is not None:
            A = Q[s.inn]; k = s.k[s.inn]; b = A[:, :, 3]; V = A-b[:, :, None]*b[:, None, :]/(k*(1+x0))[:, None, None]; V[:, 3, :] = V[:, :, 3] = b*(x0/(1+x0)); m = V[:, :, 3]; kv = V[:, 3, 3]     # rotor solid
            W = V+m[:, :, None]*m[:, None, :]/(X*k-kv)[:, None, None]; W[:, 3, :] = W[:, :, 3] = m*(X*k/(X*k-kv))[:, None]; Q[s.inn] = W                                                      # rotors eliminated
        C = (G2E.T@Q@G2E).reshape(Q.shape[:-2]+(2, 2, 2, 2)); D = np.einsum('efqp,efqpijkl->efqpijkl', s.w, C); m = (P+1)**2; ne, nf = s.id.shape[:2]
        H = np.einsum('efqpijkl,efqpbl->efqpijkb', D, s.gr, optimize=True); K = np.einsum('efqpaj,efqpijkb->efaibk', s.gr, H, optimize=True); Ms = np.einsum('efqp,qpa,qpb->efab', s.w*rho, s.N, s.N, optimize=True)
        for i in range(2): K[:, :, :, i, :, i] -= om**2*Ms
        dof = (2*s.id[..., None]+np.arange(2)).reshape(ne, nf, -1); I = np.repeat(dof, 2*m, axis=-1).ravel(); Jj = np.tile(dof, (1, 1, 2*m)).ravel(); A = sps.csc_matrix((K.reshape(-1).astype(complex), (I, Jj)), shape=(2*s.n,)*2)
        df = 2*np.pi/nf; f = (df*(np.arange(nf)[:, None]+(gx+1)/2)); nn = np.stack([np.cos(f), np.sin(f)], -1); tt = np.stack([-nn[..., 1], nn[..., 0]], -1); cp, cs = np.sqrt(LAM+2*MU), np.sqrt(MU)        # absorbing outer boundary, r = 2
        Z = cp*nn[..., :, None]*nn[..., None, :]+cs*tt[..., :, None]*tt[..., None, :]; kp = om/cp; ph = np.exp(1j*kp*2*nn[..., 0]); ui = np.stack([ph, 0*ph], -1); ti = 1j*kp*ph[..., None]*np.stack([(LAM+2*MU)*nn[..., 0], LAM*nn[..., 1]], -1)
        we = 2*df/2*gw; last = (s.nr-1)*s.nt+(np.arange(nf)[:, None]*P+np.arange(P+1)) % s.nt; rhs = np.zeros(2*s.n, complex); Kb = -1j*om*np.einsum('p,fpij,pa,pb->faibj', we, Z, LQ, LQ); fb = np.einsum('p,fpi,pa->fai', we, ti-1j*om*np.einsum('fpij,fpj->fpi', Z, ui), LQ)
        db = (2*last[..., None]+np.arange(2)).reshape(nf, -1); np.add.at(rhs, db.ravel(), fb.reshape(-1)); A = A+sps.csc_matrix((Kb.ravel(), (np.repeat(db, 2*(P+1), axis=1).ravel(), np.tile(db, (1, 2*(P+1))).ravel())), shape=A.shape)
        return sla.splu(A, permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True), diag_pivot_thresh=.01).solve(rhs).reshape(s.nr, s.nt, 2)
    def least_rank_one(s, chi, x):                                    # least value of 2 Q_s(a x b) / mu over unit vectors a, b in the cloak
        A = s.Q[s.inn]; k = s.k[s.inn]; b = A[:, :, 3]; q = 1/(1/x-1/chi) if chi != x else np.inf; C = (G2E.T@(A-b[:, :, None]*b[:, None, :]/(k*(1+q))[:, None, None])@G2E).reshape(-1, 2, 2, 2, 2)
        return min(np.linalg.eigvalsh(np.einsum('nijkl,j,l->nik', C, v, v))[:, 0].min() for t in np.linspace(0, np.pi, 90, endpoint=False) for v in [np.array([np.cos(t), np.sin(t)])])/MU
    def nodes(s):
        ne = (s.nr-1)//P; nc = ne-s.no; t = np.concatenate([[0.]]+[(e+(xi[1:]+1)/2)/nc for e in range(nc)]+[1+(e+(xi[1:]+1)/2)/s.no for e in range(s.no)]); f = np.concatenate([(e+(xi[:-1]+1)/2)*2*np.pi/s.nf for e in range(s.nf)])
        T, Fi = np.meshgrid(t, f, indexing='ij'); h = rc(Fi)*(1 if s.kind == 'physical' else DELTA); b = {'physical': 3., 'virtual': 3.5}[s.kind]; r = np.where(T < 1, h+(1-h)*np.expm1(b*T)/np.expm1(b), T); return np.stack([r*np.cos(Fi), r*np.sin(Fi)], -1)
    def outside(s, u):                                                # field at fixed points with 1.05 < r < 1.95
        rr = np.linspace(.05, .95, 9)*s.no; e = np.minimum(rr.astype(int), s.no-1); L = lag(2*(rr-e)-1)[0]; base = s.nr-1-s.no*P; ff = (np.arange(48)+.37)/48*s.nf; g = ff.astype(int); M = lag(2*(ff-g)-1)[0]
        a = np.einsum('ra,rati->rti', L, u[base+e[:, None]*P+np.arange(P+1)]); return np.einsum('fb,rfbi->rfi', M, a[:, (g[:, None]*P+np.arange(P+1)) % s.nt])
S0 = 16.                                                              # design value of the squared frequency
def light(s, x0=.5, j=.02): q = S0*x0/(x0-j*S0); return j*s*q/(q-s)   # light rotor with a resonance, X(S0) = x0
def double(s, S=(9., 25.), p=14., x0=.5): return x0*(1-(1-s/S[0])*(1-s/S[1])/(1-s/p))
def heavy(e=.1, s1=6.25, s2=36.): j = (1-e*e)/(2*e)*(1/s1-1/s2); return j, 1/(1/(j*s2)+e/(1-e))      # inertia (13) and x of Theorem 8, divided by k
def unsuitable(chi, x): return (chi > 0) & (chi < x/(1+x))              # range in which the effective material is not strongly elliptic
def errors(om, phys, virt):
    s = om*om; ref = virt.outside(virt.solve(om)); n = lambda u: np.linalg.norm(phys.outside(u)-ref)/np.linalg.norm(ref); j, x0 = heavy()
    return [n(phys.solve(om, bare=True)), n(phys.solve(om, light(s), .5)), n(phys.solve(om, double(s), .5)), n(phys.solve(om, j*s, x0)), n(phys.solve(om))]
def one(om): return errors(om, *BODIES)
def init(): global BODIES; BODIES = Body('physical', 5, 3, 21), Body('virtual', 6, 4, 18)
if __name__ == '__main__':
    if len(sys.argv) > 1:
        from multiprocessing import get_context
        oms = np.unique(np.round(np.concatenate([np.linspace(.5, 7, 66), [c+t for c in (3, 4, 5) for t in (-.03, -.01, -.003, 0, .003, .01, .03)]]), 4))
        with get_context('spawn').Pool(6, init) as pool: E = np.array(pool.map(one, oms, chunksize=2))
        init(); u = [BODIES[0].solve(4., bare=True), BODIES[0].solve(4., .5, .5), BODIES[1].solve(4.)]
        np.savez_compressed('waves.npz', om=oms, E=E.astype(np.float32), **{f'{k}{i}': v.astype(np.float32) for i, (b, w) in enumerate(((0, u[0]), (0, u[1]), (1, u[2]))) for k, v in (('xy', BODIES[b].nodes()), ('u', w.real))}); band = (oms >= 2.5) & (oms <= 6); print(f'{len(oms)} frequencies; on the band 2.5 to 6: heavy rotors at most {E[band, 3].max():.4f}, bare cavity at least {E[band, 0].min():.3f}')
    else:
        init(); print('relative difference from the virtual body, 1.05 < r < 1.95'); print('frequency  bare cavity  light rotors  two-frequency  heavy rotors  ideal cloak'); R = {}
        for om in (3., 4., 5.): R[om] = one(om); print(f'{om:9.1f}'+''.join(f'{v:14.1e}' for v in R[om]))
        j, x = heavy(); f = np.linspace(.3, 7, 67001); lim = {}
        for name, chi, x0 in (('light rotors', light, .5), ('two-frequency rotors', double, .5), ('heavy rotors', lambda s: j*s, x)):
            bad = unsuitable(chi(f*f), x0); e = np.flatnonzero(np.diff(bad.astype(int))); lim[name] = f[e]; up = [f[i] for i in e if bad[i]]
            below, above = [BODIES[0].least_rank_one(chi((g-.004)**2), x0) for g in up], [BODIES[0].least_rank_one(chi((g+.02)**2), x0) for g in up]
            print(f'{name}: not strongly elliptic near and below {", ".join(f"{g:.2f}" for g in up)}; limits {np.round(f[e], 2)}; least rank-one energy below {np.round(below, 3)}, above {np.round(above, 4)}'); assert max(below) < 0 < min(above)
        coarse = errors(4., Body('physical', 3, 2, 13), Body('virtual', 4, 2, 12)); print(f'coarse mesh, frequency 4: light rotors {coarse[1]:.1e}'); tol = 1e-3
        assert R[4.][1] < tol and R[3.][2] < tol and R[5.][2] < tol and max(R[o][4] for o in R) < tol and max(R[o][3] for o in R) < .1 and min(R[o][0] for o in R) > .1 and coarse[1] > 5*R[4.][1]; print('WAVES PASS')
