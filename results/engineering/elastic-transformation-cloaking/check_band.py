"""Checks for Theorem 7, part 4: a free cloak that is exact for all boundary data at two frequencies without a resonance between them."""
import numpy as np, sympy as sp
rng = np.random.default_rng(4); d = np.eye(3); eps = np.zeros((3, 3, 3))
for p, s in (((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((2,1,0),-1),((1,0,2),-1)): eps[p] = s
def check(name, ok, note=''): print(('PASS ' if ok else 'FAIL ')+name+(f'  [{note}]' if note else ''), flush=True); assert ok
def solid():                                                          # random positive anisotropic solid, all symmetries
    G = rng.normal(size=(6, 6)); S = G@G.T+.3*np.eye(6); ix = [(0,0),(1,1),(2,2),(1,2),(0,2),(0,1)]; C = np.zeros((3,)*4)
    for a, (i, j) in enumerate(ix):
        for b, (k, l) in enumerate(ix): C[i,j,k,l] = C[j,i,k,l] = C[i,j,l,k] = C[j,i,l,k] = S[a, b]
    return C
def ideal(Ct, F): M = np.linalg.inv(F); return np.linalg.det(F)*np.einsum('ipkq,jp,lq->ijkl', Ct, M, M)      # C_ijkl of the ideal cloak
# step A: jets of order two of plane waves fill the space that the equation permits: 3 + 9 + 18 - 3 = 27 dimensions
Ct = solid(); s = 2.3; pairs = [(j, l) for j in range(3) for l in range(j, 3)]; J = []
for _ in range(60):
    n = rng.normal(size=3); n /= np.linalg.norm(n); w, A = np.linalg.eigh(np.einsum('ijkl,j,l->ik', Ct, n, n))
    for r in range(3):
        k = np.sqrt(s/w[r])*n; a = A[:, r]; J.append(np.concatenate([a.astype(complex), 1j*np.outer(a, k).ravel(), -np.concatenate([a*k[j]*k[l] for j, l in pairs])]))
J = np.array(J); J = np.vstack([J.real, J.imag]); sv = np.linalg.svd(J, compute_uv=False); E = np.zeros((3, 30)); E[:, :3] = s*d
for c, (j, l) in enumerate(pairs):
    for i in range(3):
        for k in range(3): E[i, 12+3*c+k] = Ct[i,j,k,l]+(Ct[i,l,k,j] if j != l else 0)
check('step A: second-order jets have 27 dimensions and obey only the equation', sv[26] > 1e-3 and sv[27] < 1e-10 and np.abs(J@E.T).max() < 1e-10, f'{sv[26]:.1e}, {sv[27]:.0e}')
# step B: the derivative of the density ratio is zero, for the uniform virtual body and also for the coefficients of the ideal cloak
low = np.inf
for _ in range(400):
    U, _, W = np.linalg.svd(rng.normal(size=(3, 3))); C = solid(); Ci = ideal(C, U@np.diag(rng.uniform(.4, 1.6, 3))@W*np.sign(np.linalg.det(U@W)))
    for X in (C, Ci): B = (X+X.transpose(2, 1, 0, 3)).transpose(0, 2, 3, 1).reshape(27, 3); low = min(low, np.linalg.svd(B, compute_uv=False)[-1]/np.abs(X).max())
check('step B: v_j (C_ijkl + C_kjil) = 0 only for v = 0', low > 1e-3, f'smallest singular value {low:.2f}')
T = rng.normal(size=(3, 3)); D = np.einsum('jlp,ikq,qp->ijkl', eps, eps, T); basis = []
for v in np.eye(81): X = v.reshape((3,)*4); X = X-X.transpose(0, 3, 2, 1); X = X+X.transpose(2, 3, 0, 1); X = X-X.transpose(0, 3, 2, 1); X = X+X.transpose(2, 3, 0, 1); basis.append(X.ravel())
check('step B: tensors with both symmetries are the null forms (9 dimensions)', np.linalg.matrix_rank(np.array(basis)) == 9 and np.abs(D+D.transpose(0, 3, 2, 1)).max() < 1e-12 and np.abs(D-D.transpose(2, 3, 0, 1)).max() < 1e-12)
# step C: a null form with T = grad t, t = 0 on the boundary, has zero integral for each U; without the condition it has not
x = sp.symbols('x1:4'); bump = sp.prod([q*(1-q) for q in x]); r = lambda: sum(int(rng.integers(-3, 4))*sp.prod([q**int(rng.integers(0, 3)) for q in x]) for _ in range(4)); U = sp.Matrix([r() for _ in range(3)]); gU = U.jacobian(x)
def integral(t):
    Tm = sp.Matrix(t).jacobian(x); e = sp.expand(sum(Tm[q, p]*sp.LeviCivita(j, l, p)*sp.LeviCivita(i, k, q)*gU[i, j]*gU[k, l] for i in range(3) for j in range(3) for k in range(3) for l in range(3) for p in range(3) for q in range(3) if len({j, l, p}) == 3 and len({i, k, q}) == 3))
    for q in x: e = sp.integrate(e, (q, 0, 1))
    return sp.nsimplify(e)
z = integral([bump*(1+x[0]), bump*x[1], bump*(2-x[2])]); nz = integral([x[0]**2, x[1]*x[2], x[2]]); check('step C: exchange of the material by such a null form does not change the total energy', z == 0 and nz != 0, f'{z}; without the boundary condition {float(nz):.2f}')
# part 4: the total rotational stiffness decreases strictly between resonances, and it is zero at s = 0
bad = 0; cnt = 0
for _ in range(400):
    P = 6; a_, b_, c_ = rng.uniform(.1, 2, (P, 3)), rng.uniform(0, 1, (P, 3))*(rng.random((P, 3)) < .8), rng.normal(size=(P, 3)); f = lambda s: -np.sum(c_**2*s*b_/(a_*(a_-s*b_))); po = np.sort((a_/np.where(b_ > 0, b_, np.nan)).ravel()); po = np.r_[0, po[~np.isnan(po)]]
    for lo, hi in zip(po[:-1], po[1:]):
        g = np.linspace(lo, hi, 9)[1:-1]; cnt += 1; bad += np.any(np.diff([f(q) for q in g]) >= 0)
    assert f(0.) == 0
check('part 4: strictly decreasing between resonances', bad == 0, f'{cnt} intervals')
# the designs of waves.py have the resonances that Theorem 7, part 4, requires; k = 1 and x as in waves.py
from waves import light, double
def poles(chi, x, top): f = np.linspace(1e-3, top, 400001); g = chi(f*f)-x/(1+x); return [round(float(q), 2) for q, u, v in zip(f, g[:-1], g[1:]) if u < 0 <= v and abs(v-u) < 1]
a, b = poles(light, .5, 4), poles(double, .5, 5)
check('part 4: resonance below 4 for the light rotors; below 3 and between 3 and 5 for two frequencies', len(a) == 1 and len([q for q in b if q < 3]) == 1 and len([q for q in b if 3 < q < 5]) == 1, f'{a}, {b}')
bad = 0; cnt = 0                                                      # Lemma 6 with random design frequencies
for _ in range(400):
    N = int(rng.integers(1, 5)); si = np.cumsum(rng.uniform(.3, 2, N)); q = np.r_[(si[1:]+si[:-1])/2, si[-1]+rng.uniform(.2, 1)]; x = 10**rng.uniform(-1, 1)
    g = lambda f: x*(1-np.prod(1-f[:, None]/si, axis=1)/np.prod(1-f[:, None]/q, axis=1))-x/(1+x); e = np.r_[0, si]
    for lo, hi in zip(e[:-1], e[1:]):                                 # a pole of the effective energy: chi = k x/(k+x)
        cnt += 1; f = np.linspace(lo, hi, 4001)[1:-1]; f = f[np.abs(f[:, None]-q).min(1) > 1e-9]; v = g(f); bad += not np.any((v[:-1] < 0) & (v[1:] >= 0))
check('part 4: compound rotors have a resonance below and between the design frequencies', bad == 0, f'{cnt} intervals')
# part 4, infinitely many frequencies: f(a, N b) = f(N a, b) permits only multiples of matrices with the trace 3, -1 or 1
from scipy.optimize import least_squares
va, vb = rng.normal(size=(2, 60, 3)); f = lambda C, a, b: np.einsum('ijkl,ni,nj,nk,nl->n', C, a, b, a, b)
def roots(C, tries):
    out = []
    for _ in range(tries):
        N0 = rng.normal(size=(3, 3)); N0 *= np.sign(np.linalg.det(N0)); g = lambda x: np.r_[f(C, va, vb@x.reshape(3, 3).T)-f(C, va@x.reshape(3, 3).T, vb), 10*(np.linalg.det(x.reshape(3, 3))-1)]; r = least_squares(g, N0.ravel(), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=200)
        if np.abs(r.fun).max() < 1e-9: out.append(np.trace(r.x.reshape(3, 3)))
    return np.array(out)
lam, mu = .7, 1.; iso = lam*np.einsum('ij,kl->ijkl', d, d)+mu*(np.einsum('ik,jl->ijkl', d, d)+np.einsum('il,jk->ijkl', d, d)); aniso = np.concatenate([roots(solid(), 12) for _ in range(6)]); tr = roots(iso, 40); all_ = np.r_[aniso, tr]
check('part 4: only the traces 3, -1 and 1 occur', len(aniso) > 5 and len(tr) > 5 and np.min(np.abs(all_[:, None]-np.array([3, -1, 1])), axis=1).max() < 1e-4, f'anisotropic {np.unique(np.round(aniso, 3)).tolist()}, isotropic {np.unique(np.round(tr, 3)).tolist()}; {len(all_)} solutions')
print('BAND PASS')
