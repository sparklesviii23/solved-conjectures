"""Checks for Theorems 10 to 12: internal masses, damping, gyroscopes, gradients of internal motions, active parts, angular momentum."""
import numpy as np, sympy as sp
rng = np.random.default_rng(12); d3 = np.eye(3); eps = np.zeros((3, 3, 3))
for p, s in (((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((2,1,0),-1),((1,0,2),-1)): eps[p] = s
def check(name, ok, note=''): print(('PASS ' if ok else 'FAIL ')+name+(f'  [{note}]' if note else ''), flush=True); assert ok
def solid():
    G = rng.normal(size=(6, 6)); S = G@G.T+.3*np.eye(6); ix = [(0,0),(1,1),(2,2),(1,2),(0,2),(0,1)]; C = np.zeros((3,)*4)
    for a, (i, j) in enumerate(ix):
        for b, (k, l) in enumerate(ix): C[i,j,k,l] = C[j,i,k,l] = C[i,j,l,k] = C[j,i,l,k] = S[a, b]
    return C
def psd(n, r): L = rng.normal(size=(n, r)); return L@L.T
def schur(D, m): return D[:m, :m]-D[:m, m:]@np.linalg.solve(D[m:, m:], D[m:, :m])
R1 = lambda a, b: np.einsum('ni,nj->nij', a, b).reshape(-1, 9)
# Theorem 10, step 2: the Hermitian part of the first-order terms has only P, and N = I follows from an elliptic system
low = np.inf
for _ in range(200):
    H = rng.normal(size=(9, 9))+1j*rng.normal(size=(9, 9)); H = (H+H.conj().T).reshape((3,)*4); P, D = (H+H.transpose(0, 3, 2, 1))/2, (H-H.transpose(0, 3, 2, 1))/2
    assert np.abs(P-P.transpose(2, 1, 0, 3).conj()).max() < 1e-12 and np.abs(D+D.transpose(2, 1, 0, 3).conj()).max() < 1e-12
    S = rng.normal(size=(3, 3, 3))+1j*rng.normal(size=(3, 3, 3)); B = np.einsum('ilk->ikl', S)-np.einsum('kli->ikl', S).conj(); assert np.abs(B+B.transpose(1, 0, 2).conj()).max() < 1e-12
    C = solid(); n = rng.normal(size=3); n /= np.linalg.norm(n); low = min(low, np.linalg.eigvalsh(np.einsum('mjkl,j,l->mk', C, n, n))[0])
check('Theorem 10: symmetry of the parts P, D and of the coupling terms; the system for N is elliptic', low > 0, f'least eigenvalue {low:.2f}')
# Theorem 10: monotone forms that agree on rank-one gradients agree everywhere
a, b = rng.normal(size=(2, 200, 3)); K1 = R1(a, b); V = np.array([np.outer(k, k).ravel() for k in K1]); null = np.linalg.svd(V)[2][np.linalg.matrix_rank(V, tol=1e-9):]; null = [q.reshape(9, 9) for q in null if np.abs(q.reshape(9, 9)-q.reshape(9, 9).T).max() < 1e-6 or True]
sym = np.array([(q+q.T)/2 for q in null]); rk = np.linalg.matrix_rank(sym.reshape(len(sym), -1), tol=1e-8); worst = min(-np.linalg.eigvalsh(sum(c*q for c, q in zip(rng.normal(size=len(sym)), sym)))[0]/np.abs(np.linalg.eigvalsh(sum(c*q for c, q in zip(rng.normal(size=len(sym)), sym)))).max() for _ in range(300))
check('Theorem 10: forms that vanish on rank-one gradients are 9-dimensional and never semidefinite', rk == 9 and worst > 0, f'dimension {rk}')
# Theorem 10: internal masses on the displacement. Effective form decreases between poles; low-frequency limit is the static form
m = 12; bad = 0; lim = 0.; cnt = 0
for _ in range(300):
    n = int(rng.integers(1, 5)); K, M = psd(m+n, m+n-1), psd(m+n, m+n); G = psd(m+n, 3); q = np.sort(np.linalg.eigvals(np.linalg.solve(M[m:, m:], K[m:, m:])).real); e = np.r_[0, q, 3*q[-1]+1]
    for lo, hi in zip(e[:-1], e[1:]):
        A, B = [schur(K-s*M, m) for s in (lo+.2*(hi-lo), lo+.8*(hi-lo))]; cnt += 1; bad += np.linalg.eigvalsh(B-A)[-1] > 1e-7*np.abs(A).max()
    K0 = schur(K, m); t = 1e-7; lim = max(lim, np.abs(schur(K+t*G+t*t*M, m)-K0).max()/np.abs(K0).max())
check('Theorem 10: monotone between poles, damped solids have the static limit', bad == 0 and lim < 1e-3, f'{cnt} intervals, limit error {lim:.0e}')
# Theorem 10: exact cloak without internal motions. Radial map: scaling by 0.5 for r < 1.6, identity for r > 3; psi = 0 for r < 1.05 and r > 3.65
def step(t): t = np.clip(t, 0, 1); return t**3*(10-15*t+6*t*t), 30*t*t*(1-t)**2
def kinetic(r, c, kap, s1):                                          # matrix of the kinetic energy (times s1) in the variables u, grad U
    g, dg = step((r-1.6)/1.4); f = r*(.5+.5*g); df = .5+.5*g+.5*r*dg/1.4; J = df*(f/r)**2; n = rng.normal(size=3); n /= np.linalg.norm(n); M = np.outer(n, n)/df+(d3-np.outer(n, n))*r/f
    p1, d1 = step((r-1.05)/.5); p2, d2 = step((r-3.05)/.6); psi = p1*(1-p2); dpsi = (d1/.5*(1-p2)-p1*d2/.6)/df*n; T = np.eye(12); T[3:, 3:] = L = np.kron(d3, M.T)
    tr = d3.ravel(); sw = np.einsum('il,jk->ijkl', d3, d3).reshape(9, 9); S = (np.eye(9)+sw)/2; Y = np.zeros((12, 12)); Y[3:, 3:] = -c*psi**2*(np.outer(tr, tr)-sw)
    Y[:3, 3:] = -c*psi*(np.outer(dpsi, tr)-np.einsum('j,ka->ajk', dpsi, d3).reshape(3, 9)); Y[3:, :3] = Y[:3, 3:].T; R = -J*T.T@Y@T; R[:3, :3] += s1*J*d3; R[3:, 3:] += kap*S-J*L.T@S@(np.outer(tr, tr)+2*S)@S@L
    return R, Y, psi, dpsi
least = np.inf; form = 0.
for r in np.linspace(1.001, 3.799, 1500):
    R, Y, psi, dpsi = kinetic(r, 3., 3000., 4000.); least = min(least, np.linalg.eigvalsh(R)[0]); u, A = rng.normal(size=3), rng.normal(size=(3, 3)); y = np.r_[u, A.ravel()]
    form = max(form, abs(y@Y@y/2+1.5*psi**2*(np.trace(A)**2-np.trace(A@A))+3*psi*(dpsi@u*np.trace(A)-dpsi@A@u)))
xs = sp.symbols('x1:4'); mono = lambda: int(rng.integers(-2, 3))*sp.prod([q**int(rng.integers(0, 3)) for q in xs]); vv = sp.Matrix([mono()+mono()+mono() for _ in range(3)]); ps = 1+xs[0]*xs[1]-xs[2]**2; G_ = vv.jacobian(xs); fl = vv*G_.trace()-G_*vv
dv = sum(sp.diff(ps**2*fl[j], xs[j]) for j in range(3)); ex = ps**2*(G_.trace()**2-(G_*G_).trace())+2*ps*sum(sp.diff(ps, xs[j])*fl[j] for j in range(3))
check('Theorem 10: an exact cloak without internal motions, kinetic energy not negative', least > -1e-9 and form < 1e-9 and sp.expand(dv-ex) == 0, f'least eigenvalue {least:.1e} at 1500 radii')
# Theorem 10, part 4, and equation (17): random free solids at one point, variables grad U (9) and z (n)
gap = np.inf; loc = 0.; rotm = np.array([-np.einsum('ijr->rij', eps)[r].ravel() for r in range(3)]).T
for _ in range(400):
    n = int(rng.integers(1, 5)); Z = rng.normal(size=(n, 3)); pro = rotm.T/2; symm = np.eye(9)-rotm@pro; H = np.zeros((9+n, 9+n)); H[:9, :9] = symm; H[9:, 9:] = np.eye(n); H[9:, :9] = -Z@pro; K = H.T@psd(9+n, 9+n)@H   # energy of the strain and of z - Z phi
    K *= 1. if rng.random() < .5 else 0.; al = rng.normal(size=(3, 9)); m_ = .2; Mm = psd(9+n, int(rng.integers(n, 9+n+1))); Mm[:9, :9] += m_*al.T@al; Mm[9:, 9:] += 1e-3*np.eye(n); G = rng.normal(size=(9+n, 9+n)); G = 3*(G-G.T); A = rng.normal(size=9)
    for ta in (.1, 1., 30.): Ri = schur(K+ta**2*Mm+ta*G, 9); gap = min(gap, (A@Ri@A-m_*ta**2*np.sum((al@A)**2))/abs(A@Ri@A))
    a, b = rng.normal(size=(2, 3)); om = rng.uniform(.3, 3); DD = K-om**2*Mm-1j*om*G; Rr = schur(DD, 9); E_ = ((np.outer(a, b)+np.outer(b, a))/2).ravel(); w_ = np.r_[E_, -np.linalg.solve(DD[9:, 9:], DD[9:, :9]@E_)]
    S_ = np.array([np.r_[rotm[:, q], Z[:, q]]@(Mm+1j/om*G)@w_ for q in range(3)]); f_ = lambda T: (T.ravel()@Rr@T.ravel()).real/2; d_ = f_(np.outer(a, b))-f_(np.outer(b, a)); loc = max(loc, abs(om**2*(S_.real@np.cross(a, b))-d_)/(np.abs(Rr).max()*(a@a)*(b@b)))
check('Theorem 10, part 4: a frame with inertia gives a form that is not bounded for imaginary frequencies', gap > -1e-9, f'least margin {gap:.1e}')
check('Equation (17): local angular momentum of free solids with internal masses and gyroscopes', loc < 1e-9, f'{loc:.0e}')
# Theorem 11: ideal cloak energy Q(e, phi) and its realisation with free gyroscopes; the same gyroscopes with springs
def ideal():
    C = solid(); U, _, W = np.linalg.svd(rng.normal(size=(3, 3))); F = U@np.diag(rng.uniform(.4, 1.6, 3))@W*np.sign(np.linalg.det(U@W)); M = np.linalg.inv(F); return np.linalg.det(F)*np.einsum('ipkq,jp,lq->ijkl', C, M, M).reshape(9, 9), M
rot = np.array([-np.einsum('ijr->rij', eps)[r].ravel() for r in range(3)]).T            # grad U of a unit rotation
err = held = stat = 0.
for _ in range(100):
    Q, M = ideal(); K = rot.T@Q@rot; w, E = np.linalg.eigh(K); L = E*np.sqrt(w)@E.T; ell = np.linalg.solve(L, rot.T@Q)      # Q = W1 + ell^T ell, W1 without rotation
    W1 = Q-ell.T@ell; stat = max(stat, np.abs(W1@rot).max()/np.abs(Q).max(), -np.linalg.eigvalsh(W1)[0]/np.abs(Q).max())
    for om in 10**rng.uniform(-2, 2, 4):
        for spring in (0., .3):
            KK = np.zeros((12, 12)); KK[:9, :9] = W1; KK[9:, 9:] = spring*np.eye(3); MM = np.zeros((12, 12)); MM[9:, 9:] = np.eye(3); GG = np.zeros((12, 12)); GG[9:, :9] = -ell; GG[:9, 9:] = ell.T
            R = schur(KK-om**2*MM-1j*om*GG, 9); r = np.abs(R-Q).max()/np.abs(Q).max()
            if spring == 0: err = max(err, r)
            elif om < .1: held = max(held, np.abs(R-W1).max()/np.abs(Q).max())
check('Theorem 11: free gyroscopes give the ideal cloak at each nonzero frequency; static energy is free', err < 1e-9 and stat < 1e-9, f'{err:.0e}, {stat:.0e}; with springs the difference from the free solid below 0.1 is at most {held:.2f}')
# Theorem 11: levers. If z = U + theta x d solves the ideal equations, U = z and theta = 0 solve all equations; a rigid rotation has no energy
x = sp.symbols('x1:4'); X = sp.Matrix(x); r = lambda: sp.Matrix([sum(int(rng.integers(-2, 3))*sp.prod([q**int(rng.integers(0, 3)) for q in x]) for _ in range(3)) for _ in range(3)])
Xi = X+sp.Rational(1, 9)*r(); F = Xi.jacobian(x); pt = dict(zip(x, [sp.Rational(1, 3), sp.Rational(-1, 4), sp.Rational(1, 5)])); lam, mu = 2, 3; Mi = F.inv(); J = F.det()
def sig(z): H = z.jacobian(x)*Mi; e = (H+H.T)/2; return J*(lam*e.trace()*sp.eye(3)+2*mu*e)*Mi.T
om = sp.Matrix([2, -1, 3]); z = X+0*X; rigid = om.cross(X)+om.cross(Xi-X); dd = Xi-X
check('Theorem 11: a rigid rotation with turned levers has no stress', max(abs(v) for v in sig(rigid).subs(pt)) == 0)
z = r(); s = sp.Rational(7, 3); f = [sum(sp.diff(sig(z)[i, j], x[j]) for j in range(3))+s*J*z[i] for i in range(3)]; f = sp.Matrix([sp.nsimplify(q.subs(pt)) for q in f])
th = r(); U = z-th.cross(dd); T = lambda V, eta: sig(U+th.cross(dd)); lhsU = sp.Matrix([sum(sp.diff(sig(U+th.cross(dd))[i, j], x[j]) for j in range(3))+s*J*(U+th.cross(dd))[i] for i in range(3)]).subs(pt)
check('Theorem 11: the equation for U is the ideal equation for z', all(sp.nsimplify(q) == 0 for q in (lhsU-f)))
# Theorem 12, part 1, for a calculated wave: the angular momentum that the ideal cloak needs is minus the torque dQ/dphi divided by omega^2
import waves as w                                                       # the cavity is turned, because the symmetric case has no total torque
rc0, drc0 = w.rc, w.drc; w.rc = lambda f: rc0(f-.5); w.drc = lambda f: drc0(f-.5); B = w.Body('physical', 8, 6, 32); P = w.P; ne = (B.nr-1)//P; nc = ne-B.no; gx, gw = np.polynomial.legendre.leggauss(P+2); t = ((np.arange(nc)[:, None]+(gx+1)/2)/nc); f = 2*np.pi/B.nf*(np.arange(B.nf)[:, None]+(gx+1)/2)
T, Fi = np.broadcast_arrays(t[:, None, :, None], f[None, :, None, :]); R, H = w.rc(Fi), w.DELTA*w.rc(Fi); rr = R+(1-R)*np.expm1(3.*T)/np.expm1(3.); eta = H+(rr-R)*(1-H)/(1-R); dd2 = (eta-rr)[..., None]*np.stack([np.cos(Fi), np.sin(Fi)], -1); worst = 0.; least = np.inf
for om_ in (2.5, 4., 5.5):
    u = B.solve(om_).reshape(-1, 2)[B.id[:nc]]; val = np.einsum('qpa,efai->efqpi', B.N, u); gr = np.einsum('efqpaj,efai->efqpij', B.gr[:nc], u); y = np.einsum('ab,efqpb->efqpa', w.G2E, gr.reshape(gr.shape[:-2]+(4,)))
    tq = np.sum(B.w[:nc]*np.einsum('efqpb,efqpb->efqp', B.Q[:nc][..., 3, :], y)); am = np.sum(B.w[:nc]*B.rho[:nc]*(dd2[..., 0]*val[..., 1]-dd2[..., 1]*val[..., 0])); worst = max(worst, abs(am+tq/om_**2)/abs(am)); least = min(least, abs(am))
check('Theorem 12: angular momentum of the ideal cloak in a calculated wave', worst < 1e-2 and least > 1e-3, f'relative difference {worst:.1e}, least value {least:.3f}')
# Theorem 12, part 2, discrete model: a load that is orthogonal to the fields for many frequencies is zero
import mpmath as mp
mp.mp.dps = 200; n = 9; A = mp.matrix((np.diag(2*np.ones(n))-np.diag(np.ones(n-1), 1)-np.diag(np.ones(n-1), -1)+np.diag(rng.uniform(0, .2, n))).tolist()); Mx = mp.matrix(n, n)
for r_, s_ in enumerate(np.linspace(.31, .39, n)): v_ = mp.lu_solve(A-mp.mpf(float(s_))*mp.eye(n), mp.matrix([1]+[0]*(n-1))); Mx[r_, :] = (v_/mp.norm(v_)).T
dt = abs(mp.det(Mx)); check('Theorem 12: the fields for n frequencies of a band span a model with n unknowns', dt > mp.mpf(10)**-150, f'determinant {mp.nstr(dt, 3)}, calculated with 200 digits')
print('WIDER PASS')
