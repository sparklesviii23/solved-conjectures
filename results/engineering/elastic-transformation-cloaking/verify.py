"""Exact and numerical checks for the elastic cloaking theorems.  Run: python verify.py   (about 1 min)

Notation.  M = F_Xi^-1,  K_i = director gradient i,  N_i = K_i M,  M_0 = M, M_i = N_i.
Index 0 is the displacement; indices 1..m are the directors.
"""
import itertools, random, sys
import numpy as np, sympy as sp
random.seed(7)
R3 = range(3); fails = []
def check(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{note}]' if note else ''), flush=True)
    if not ok: fails.append(name)
rat = lambda: sp.Rational(random.randint(-9, 9), random.randint(1, 5))

# ---------------------------------------------------------------- source equations (5.100)/(5.171)
def iso(p, i, P, b, Q): return p[0]*int(i == P and b == Q) + p[1]*int(i == b and P == Q) + p[2]*int(i == Q and b == P)
def source_eqs(P, Ms, n):
    m = len(Ms)
    return [sum(Ms[s][c, A]*iso(P[s][r], a, A, b, Q) - Ms[s][a, A]*iso(P[s][r], c, A, b, Q) for s in range(m) for A in range(n))
            for c, a in itertools.combinations(range(n), 2) for b in range(n) for Q in range(n) for r in range(m)]
def from_channels(T, S, K, n):
    return [[((T[i, j]-S[i, j])/n, (S[i, j]+K[i, j])/2, (S[i, j]-K[i, j])/2) for j in range(T.cols)] for i in range(T.rows)]
def reduced_eqs(T, S, K, Ms):          # S M = s I,  T M symmetric,  K M = 0   (n = 3)
    m = len(Ms); out = []; Z = sp.zeros(3)
    for r in range(m):
        s, t, k = (sum((C[r, q]*Ms[q] for q in range(m)), Z) for C in (S, T, K))
        out += [s[i, j] for i in R3 for j in R3 if i != j] + [s[0, 0]-s[1, 1], s[1, 1]-s[2, 2]]
        out += [t[0, 1]-t[1, 0], t[0, 2]-t[2, 0], t[1, 2]-t[2, 1]] + list(k)
    return out
def coeff(E, x): return sp.Matrix([[sp.expand(e).coeff(v) for v in x] for e in E])
def gram(r, k):
    G = sp.Matrix(r, k, lambda i, j: rat()); return G*G.T
def pad(K): out = sp.zeros(4); out[1:, 1:] = K; return out
def proj(v): return sp.eye(len(v)) - v*v.T/(v.T*v)[0]

x = sp.symbols('x0:36'); Ms = [sp.Matrix(3, 3, x[9*k:9*k+9]) for k in range(4)]
v = sp.Matrix([1, rat(), rat(), rat()]); v0 = sp.Matrix([0, 1, 2, -1]); e0 = sp.Matrix([1, 0, 0, 0]); pv = proj(v); pk = proj(sp.Matrix(v[1:]))
T, S, K = gram(4, 4), gram(4, 4), pad(gram(3, 3))
cases = {  # name: (T, S, K, expected dimension of the space of admissible M)
 'positive energy': (T, S, K, 1),
 'indefinite, S nonsingular': (-T, sp.diag(1, -1, 2, -3), sp.zeros(4), 1),
 'S singular, K_C > 0': (T, pv*S*pv, K, 1),
 'S singular with v_0 = 0': (T, proj(v0)*S*proj(v0), pad(proj(sp.Matrix(v0[1:]))*gram(3, 3)*proj(sp.Matrix(v0[1:]))), 1),
 'S, K share (1,v)': (T, pv*S*pv, pad(pk*gram(3, 3)*pk), 6),
 'S, T, K share (1,v)': (pv*T*pv, pv*S*pv, pad(pk*gram(3, 3)*pk), 9),
 'fluid: mu = b2 = 0, C > 0': (T, proj(e0)*S*proj(e0), K, 6)}
for name, (t, s, k, dim) in cases.items():
    a = coeff(source_eqs(from_channels(t, s, k, 3), Ms, 3), x); b = coeff(reduced_eqs(t, s, k, Ms), x)
    ra, rb, rj = a.rank(), b.rank(), a.col_join(b).rank(); N = a.nullspace()
    dimM = sp.Matrix.hstack(*N)[:9, :].rank()
    check(f'108 equations = reduced form; {name}', a.shape == (108, 36) and ra == rb == rj and dimM == dim, f'rank {ra}, dim of M-space {dimM}')

# ---------------------------------------------------------------- explicit cloak in the exceptional class
X = sp.Matrix(sp.symbols('X1:4')); eps = sp.Rational(1, 10)
psi = (1 + X[0]**2/3 + X[1]*X[2]/5 + X[2]**4/7)              # any potential: Xi = grad(psi-type) is symmetric
phi = X.dot(X)/2 + eps*psi; Xi = sp.Matrix([sp.diff(phi, q) for q in X]); Fx = Xi.jacobian(X)
pt = {X[0]: sp.Rational(1, 2), X[1]: -sp.Rational(1, 3), X[2]: sp.Rational(2, 3)}
F0 = Fx.subs(pt); M0 = F0.inv(); t, s, k, _ = cases['S, K share (1,v)']
D = [v[i]*(X - Xi) for i in (1, 2, 3)]; Ks = [d.jacobian(X).subs(pt) for d in D]
E = source_eqs(from_channels(t, s, k, 3), [M0]+[q*M0 for q in Ks], 3)
check('explicit exceptional cloak: directors D_i = D~_i + v_i (X - Xi) satisfy all 108 equations', all(sp.simplify(q) == 0 for q in E) and M0 != M0[0, 0]*sp.eye(3))
nons = sp.Matrix(3, 3, [1, 2, 0, 0, 1, 1, 1, 0, 3]); t, s, k, _ = cases['S, T, K share (1,v)']
E = source_eqs(from_channels(t, s, k, 3), [nons]+[v[i]*(nons-sp.eye(3)) for i in (1, 2, 3)], 3)
check('non-symmetric map in the smaller exceptional class', all(sp.simplify(q) == 0 for q in E))

# ---------------------------------------------------------------- energy of a rigid rotation
gen = [sp.Matrix(3, 3, lambda i, j: -sp.LeviCivita(i, j, q)) for q in R3]
Q = sp.Matrix(3, 3, sp.symbols('q0:9')); al = Q.trace()/3; H = (Q+Q.T)/2 - al*sp.eye(3); W = (Q-Q.T)/2
nrm = lambda A: (A.T*A).trace(); ds = lambda A: (A+A.T)/2 - A.trace()/3*sp.eye(3)
check('sum_k |dev sym(E_k M)|^2 = (3/2)|H|^2 + (5/6)|W|^2', sp.expand(sum(nrm(ds(g*Q)) for g in gen) - sp.Rational(3, 2)*nrm(H) - sp.Rational(5, 6)*nrm(W)) == 0)

# ---------------------------------------------------------------- numerical search, 2D and 3D, positive energies
rng = np.random.default_rng(0)
def material(n, m):
    G = [rng.normal(size=(m+1, m+1)) for _ in range(3)]; T, S, K = [g@g.T + .02*np.eye(m+1) for g in G]
    K[0, :] = K[:, 0] = 0; return T, S, K
def linear_system(n, T, S, K, M):
    m = T.shape[0]; d = np.eye(n); Id = [np.einsum('aA,bB->aAbB', d, d), np.einsum('ab,AB->aAbB', d, d), np.einsum('aB,bA->aAbB', d, d)]
    C = np.einsum('sr,aAbB->sraAbB', (T-S)/n, Id[0]) + np.einsum('sr,aAbB->sraAbB', (S+K)/2, Id[1]) + np.einsum('sr,aAbB->sraAbB', (S-K)/2, Id[2])
    rows = []
    for c, a in itertools.combinations(range(n), 2):
        L = np.zeros((m, n, n, m, n, n))         # coefficient of M_s[i,A] in equation (r,b,Q)
        for s in range(m):
            L[s, c, :] += np.transpose(C[s, :, a], (1, 0, 2, 3)); L[s, a, :] -= np.transpose(C[s, :, c], (1, 0, 2, 3))
        rows.append(L.reshape(m*n*n, -1).T)
    L = np.vstack(rows); return L[:, n*n:], -L[:, :n*n]@M.ravel(), C
for n in (2, 3):
    worst, bound = 1e9, 1e9
    for trial in range(1500):
        T_, S_, K_ = material(n, n); M = np.eye(n) + rng.normal(size=(n, n)); A, h, C = linear_system(n, T_, S_, K_, M)
        z, *_ = np.linalg.lstsq(A, h, rcond=None); dev = np.linalg.norm(M - np.trace(M)/n*np.eye(n)); worst = min(worst, np.linalg.norm(A@z-h)/dev/np.linalg.norm(S_))
        if n == 3 and trial < 300:               # least rotation energy over all director fields versus the bound
            E3 = [np.array(g.tolist(), float) for g in gen]; Hq = sum(np.einsum('ai,sraAbB,bj->siArjB', g, C, g) for g in E3).reshape(36, 36)
            a00, a01, a11 = Hq[:9, :9], Hq[:9, 9:], Hq[9:, 9:]; q = M.ravel(); low = .5*q@(a00 - a01@np.linalg.solve(a11, a01.T))@q
            meff = .5/np.linalg.inv(S_)[0, 0]; P = M - np.trace(M)/3*np.eye(3); h_, w_ = (P+P.T)/2, (P-P.T)/2
            bound = min(bound, low/(meff*(1.5*(h_**2).sum() + 5/6*(w_**2).sum())))
    check(f'{n}D: no solution for 1500 random materials and maps', worst > 0, f'least relative residual {worst:.2e}')
check('least rotation energy >= mu_eff ( 3/2 |H|^2 + 5/6 |W|^2 )', bound >= 1 - 1e-9, f'least ratio {bound:.4f}')

# ---------------------------------------------------------------- gradient solids: all polynomial and exponential maps
lam, mu, be = sp.Rational(3, 2), sp.Integer(2), sp.Rational(5, 3); y = sp.symbols('y1:4')
def curl(U): return [sum(sp.LeviCivita(i, j, k)*sp.diff(U[k], y[j]) for j in R3 for k in R3) for i in R3]
def stress(Y, w, beta):
    U = [sum(sp.LeviCivita(i, j, k)*w[j]*Y[k] for j in R3 for k in R3) for i in R3]; c = curl(U); dv = sum(sp.diff(U[i], y[i]) for i in R3)
    return [lam*dv*int(i == j) + mu*(sp.diff(U[i], y[j])+sp.diff(U[j], y[i])) - beta*(sp.diff(c[i], y[j])+sp.diff(c[j], y[i])) for i in R3 for j in range(i, 3)]
mons = [y[0]**i*y[1]**j*y[2]**k for i in range(5) for j in range(5) for k in range(5) if i+j+k <= 4]
un = sp.symbols(f'c0:{3*len(mons)}'); Yp = [sum(un[len(mons)*i+q]*mo for q, mo in enumerate(mons)) for i in R3]
rows = []
for w in np.eye(3, dtype=int).tolist():
    for q in stress(Yp, w, be): rows += list(sp.Poly(sp.expand(q), *y).coeffs())
ix = {u: i for i, u in enumerate(un)}; Mx = sp.zeros(len(rows), len(un))
for i, r in enumerate(rows):
    for u, c in sp.expand(r).as_coefficients_dict().items(): Mx[i, ix[u]] = c
from sympy.polys.matrices import DomainMatrix
null = len(un) - DomainMatrix.from_Matrix(Mx).to_field().rank()
check('gradient solid: polynomial inverse maps of degree <= 4', null == 4, f'solution space dimension {null} = scaling + translations')
kk = sp.symbols('k', nonzero=True); yh = sp.symbols('h1:4'); good = True
for kv in ([kk, 0, 0], [kk, sp.I*kk, 0]):          # up to rotation: every complex wave vector with k.k != 0, and k.k = 0
    ex = sp.exp(sum(a*b for a, b in zip(kv, y))); Yx = [q*ex for q in yh]; rows = []
    for w in ([1, 0, 0], [0, 1, 0], [0, 0, 1]): rows += [sp.expand(sp.simplify(q/ex)) for q in stress(Yx, w, be)]
    A = coeff(rows, yh); minors = [sp.factor(A.extract(list(r), [0, 1, 2]).det()) for r in itertools.combinations(range(A.rows), 3)]
    g = sp.factor(sp.gcd_list([m_ for m_ in minors if m_ != 0])); good &= g != 0 and sp.simplify(g/kk**sp.degree(g, kk)).is_number
check('gradient solid: no exponential inverse map', good)
print('ALL PASS' if not fails else f'FAILED: {fails}'); sys.exit(bool(fails))
