"""Checks for section 5 of PROOF.md: initial stress, supports, resonators, frequency bands, approximate cloaks, fluids."""
import numpy as np, sympy as sp, mpmath as mp
rng = np.random.default_rng(2); d = np.eye(3)
def check(name, ok, note=''): print(('PASS ' if ok else 'FAIL ')+name+(f'  [{note}]' if note else ''), flush=True); assert ok
eps = np.zeros((3, 3, 3))
for p, s in (((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((2,1,0),-1),((1,0,2),-1)): eps[p] = s
cross = lambda w: -np.einsum('ijk,k->ij', eps, w)                     # cross(w) x = w x x
BASIS = [np.outer(d[i], d[j])+np.outer(d[j], d[i])*(i != j) for i in range(3) for j in range(i, 3)]+[cross(w) for w in d]
def ideal(F, lam=1.3, mu=.8):
    """Matrix of 2Q for the ideal cloak; variables: e = sym grad U (6 numbers), axial vector phi (3 numbers)."""
    M = np.linalg.inv(F); J = np.linalg.det(F); s = [(G@M+(G@M).T)/2 for G in BASIS]
    return J*np.array([[lam*np.trace(a)*np.trace(b)+2*mu*np.sum(a*b) for b in s] for a in s])
split = lambda Q: (Q[:6, :6], Q[:6, 6:], Q[6:, 6:])
def rotor_solid(Q, x0):                                              # V(e, psi) = min over t of Q(e, psi+t) + x0 t^2 / 2
    A, B, K = split(Q); R = np.linalg.inv(x0*d+K); return np.block([[A-B@R@B.T, x0*B@R], [x0*R@B.T, x0*K@R]])
def effective(V, X):                                                 # stationary over theta of V(e, phi-theta) - X theta^2 / 2
    A, B, K = split(V); D = np.linalg.inv(X*d-K); return np.block([[A+B@D@B.T, X*B@D], [X*D@B.T, X*K@D]])
def sample():
    U, _, W = np.linalg.svd(rng.normal(size=(3, 3))); F = U@np.diag(rng.uniform(.25, 2, 3))@W; F[0] *= np.sign(np.linalg.det(F)); return F
err = pos = up = 0.; tight = 0.
for _ in range(400):
    Q = ideal(sample()); n = np.linalg.norm(Q); k = np.linalg.eigvalsh(split(Q)[2])[-1]; x0 = k*10**rng.uniform(-1.5, 1.5); V = rotor_solid(Q, x0)
    err = max(err, np.linalg.norm(effective(V, x0)-Q)/n); pos = min(pos, np.linalg.eigvalsh(V)[0]/n)
    e = rng.uniform(.02, .6); r = rng.uniform(1.05, 4); s1, s2 = 1., r; j = k*(1-e*e)/(2*e)*(1/s1-1/s2)*(1 if rng.random() < .5 else 10**rng.uniform(0, 2)); x0 = 1/(1/(j*s2)+e/(k*(1-e))); V = rotor_solid(Q, x0)
    for s in np.linspace(s1, s2, 7):
        if abs(j*s-x0) < 1e-9*x0: continue
        E = effective(V, j*s); up = min(up, np.linalg.eigvalsh(E-(1-e)*Q)[0]/n, np.linalg.eigvalsh((1+e)*Q-E)[0]/n)
        tight = max(tight, abs(np.linalg.eigvalsh(np.linalg.pinv(np.linalg.cholesky(Q+1e-13*n*np.eye(9)))@(E-Q)@np.linalg.pinv(np.linalg.cholesky(Q+1e-13*n*np.eye(9))).T)).max()/e)
check('Section 5.4: free solid with rotors = ideal cloak at the design frequency', err < 1e-9, f'largest relative error {err:.1e}')
check('Section 5.4: the energy of this solid is not negative', pos > -1e-12, f'{pos:.1e}')
check('Theorem 8: error at most e on the whole band when j >= k(1-e^2)/(2e) (1/s1-1/s2)', up > -1e-9, f'margin {up:.1e}, largest error / e = {tight:.3f}')
# the first version of this test used nearly singular F; the residual there is rounding: repeat one such case with 60 digits
mp.mp.dps = 60; F = np.array([[1., .2, .1], [.3, 1., .2], [1.3, 1.2, .3+1e-3]]); F[2] *= np.sign(np.linalg.det(F)); Q = mp.matrix(ideal(F).tolist()); Q = (Q+Q.T)/2; x0 = mp.mpf('.1'); I3 = mp.eye(3)
A, B, K = Q[:6, :6], Q[:6, 6:], Q[6:, 6:]; R = (x0*I3+K)**-1; KV = K-K*R*K; BV = x0*B*R; AV = A-B*R*B.T; D = (x0*I3-KV)**-1
res = max(mp.norm(AV+BV*D*BV.T-A), mp.norm(x0*BV*D-B), mp.norm(x0*KV*D-K))/mp.norm(Q); dbl = np.linalg.norm(effective(rotor_solid(ideal(F), .1), .1)-ideal(F))/np.linalg.norm(ideal(F))
check('Section 5.4: nearly singular map, 60 digits', res < mp.mpf(10)**-40, f'{mp.nstr(res, 2)}; double precision {dbl:.1e}')
# general bound on the inertia: f(s) = stationary value of a(v,z) - s m(z), with f(0) = 0
worst = np.inf; used = 0; same = 0.
for _ in range(4000):
    n = rng.integers(1, 5); T = rng.normal(size=(n, n)); aa = rng.uniform(.05, 1, n); bb = 10**rng.uniform(-1.5, 1, n); c = rng.normal(size=n); free0 = n > 1 and rng.random() < .3
    if free0: aa[0] = c[0] = 0                                          # an internal motion without stiffness
    if n > 2 and rng.random() < .3: bb[1] = 0                          # an internal motion without inertia
    A, m, b = T.T@np.diag(aa)@T, T.T@np.diag(bb)@T, T.T@c; on = aa > 0; a0 = np.sum(c[on]**2/aa[on])
    f = lambda s: -np.sum(c[on]**2*s*bb[on]/(aa[on]*(aa[on]-s*bb[on])))  # diagonal form, no cancellation; the matrix form is compared below
    J = np.sum(c[on]**2*bb[on]/aa[on]**2); p = np.max(aa/np.maximum(bb, 1e-2))
    s1 = p*10**rng.uniform(-1.5, 1); s2 = s1*rng.uniform(1.02, 1.6); v = np.array([f(s) for s in np.linspace(s1, s2, 60)])
    if v.min() <= 0 or np.any(np.diff(v) > 0): continue               # f must be positive and without a pole on the band
    same = max(same, abs(a0-b@np.linalg.solve(A-s1*m, b)-v[0])/(a0+v[0]))
    used += 1; k = 2*v[0]*v[-1]/(v[0]+v[-1]); e = (v[0]-v[-1])/(v[0]+v[-1]); k = (v[0]+v[-1])/2; worst = min(worst, J/(k*(1-e*e)/(2*e)*(1/s1-1/s2)))
check('Theorem 8: least inertia for any free solid with internal parts', worst >= 1-1e-9 and used > 300 and same < 1e-6, f'{used} cases, least ratio {worst:.6f}, matrix form differs by at most {same:.0e}')
s = sp.symbols('s')                                                    # Lemma 6
def resonator(S, x, P):
    f = sp.prod([1-s/q for q in S])/sp.prod([1-s/q for q in P]); chi = sp.together(x*(1-f)); m = [sp.simplify(-sp.residue(chi, s, q)/q**2) for q in P]
    return sp.simplify(sum(s*a*q/(q-s) for a, q in zip(m, P))-chi) == 0 and all(a > 0 for a in m) and all(chi.subs(s, q) == x for q in S), [float(a) for a in m], [float(q) for q in P]
R = sp.Rational; S = [R(1), R(3), R(4), R(9)]; PU = [R(3, 2), R(7, 2), R(5), R(11)]; PL = [R(1, 2), R(2), R(16, 5), R(6)]; c = [(resonator(S[:n], 1, PU[:n-1]+[PU[n-1]]), resonator(S[:n], -1, PL[:n])) for n in range(1, 5)]
check('Lemma 6: compound resonators, 1 to 4 frequencies, x > 0 and x < 0', all(p[0] and q[0] for p, q in c)); (_, mm, qm), (_, mp_, qp) = c[-1]
err = 0.; low = np.inf; rot = 0.                                        # Theorem 7: full matrices of energy and inertia, 9 + 72 variables
for _ in range(40):
    Q = ideal(sample()); G = rng.normal(size=(6, 6)); Q0 = np.zeros((9, 9)); Q0[:6, :6] = G@G.T+.1*np.eye(6); w, U = np.linalg.eigh(Q-Q0); Lp, Lm = np.sqrt(np.maximum(w, 0))[:, None]*U.T, np.sqrt(np.maximum(-w, 0))[:, None]*U.T
    res = [(a, q, Lp) for a, q in zip(mp_, qp)]+[(a, q, Lm) for a, q in zip(mm, qm)]; n = 9*(1+len(res)); A = np.zeros((n, n)); B = np.zeros((n, n)); A[:9, :9] = Q0; Zm = np.zeros((n, 9)); Zm[:9] = np.eye(9)
    for i, (a, q, L_) in enumerate(res, 1):
        b = slice(9*i, 9*i+9); A[:9, :9] += a*q*L_.T@L_; A[:9, b] -= a*q*L_.T; A[b, :9] -= a*q*L_; A[b, b] += a*q*np.eye(9); B[b, b] = a*np.eye(9); Zm[b] = L_
    low = min(low, np.linalg.eigvalsh(A)[0]/np.linalg.norm(A)); rot = max(rot, np.linalg.norm(A@Zm[:, 6:])/np.linalg.norm(A)); st = A[:9, :9]-A[:9, 9:]@np.linalg.solve(A[9:, 9:], A[9:, :9]); err = max(err, np.linalg.norm(st-Q0)/np.linalg.norm(Q0))
    for q in S: D = A-float(q)*B; err = max(err, np.linalg.norm(D[:9, :9]-D[:9, 9:]@np.linalg.solve(D[9:, 9:], D[9:, :9])-Q)/np.linalg.norm(Q))
check('Theorem 7: free solid with resonators is exact at 4 frequencies and has the given static energy', err < 1e-8, f'largest relative error {err:.1e}')
check('Theorem 7: energy not negative, rotations with the internal parts cost nothing', low > -1e-12 and rot < 1e-12, f'{low:.1e}, {rot:.1e}')
Q = ideal(sample()); A, B_, K = split(Q); w = np.linalg.eigvalsh(A-B_@np.linalg.solve(K, B_.T)); check('Section 5.4: with rotors only, three strains cost no energy in statics', np.sum(np.abs(w) < 1e-9*w[-1]) == 3)
# averages over directions used in the global bound
N = rng.normal(size=(3, 3)); H = (N+N.T)/2-np.trace(N)/3*d; W = (N-N.T)/2; x = sp.symbols('x1:4'); th, ph = sp.symbols('th ph'); g = (sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th))
z, w = np.polynomial.legendre.leggauss(8); az = np.arange(16)*np.pi/8; av = sum(wi/2/16*(lambda q: (N@q)@(N@q)-(q@N@q)**2)(np.array([np.sqrt(1-zi**2)*np.cos(t), np.sqrt(1-zi**2)*np.sin(t), zi])) for zi, wi in zip(z, w) for t in az)
check('Theorem 6: average over directions = |H|^2/5 + |W|^2/3', abs(av-np.sum(H*H)/5-np.sum(W*W)/3) < 1e-12)
low = np.inf
for a in (.2, .5, .8):
    for h in (1e-3, .05, .5*a):
        for p in (1., 1.5, 2., 4.):
            r = np.linspace(h, 1, 40001); g = a+(1-a)*((r-h)/(1-h))**p; q = np.gradient(g, r)-g/r
            low = min(low, np.trapezoid(q*q*4*np.pi*r**2, r)/(5*np.pi/6*(a-h)**3*(a+3*h)))
check('Theorem 6: total energy of three rotations, radial maps', low >= 1, f'least ratio to the bound {low:.2f}')
low = np.inf; z, wz = np.polynomial.legendre.leggauss(12)                # radial map combined with a rotation by the angle A(1-r)^p around the axis e3
for a_, h in ((.3, .01), (.6, .1), (.8, .3)):
    for A_ in (.5, 1.5, np.pi, 5.):
        for p in (1, 3):
            r = np.linspace(h, 1, 1501); g = a_+(1-a_)*(r-h)/(1-h); gp = (1-a_)/(1-h); al = A_*(1-r)**p; dal = -A_*p*(1-r)**(p-1); tot = np.zeros_like(r)
            for zi, wi in zip(z, wz):
                n = np.array([np.sqrt(1-zi*zi), 0, zi]); Rn = np.stack([n[0]*np.cos(al), n[0]*np.sin(al), 0*al+zi], -1); Ro = np.zeros((len(r), 3, 3)); Ro[:, 0, 0] = Ro[:, 1, 1] = np.cos(al); Ro[:, 1, 0] = np.sin(al); Ro[:, 0, 1] = -np.sin(al); Ro[:, 2, 2] = 1
                Mm = np.einsum('ri,j->rij', gp*Rn+(g*dal)[:, None]*np.cross(d[2], Rn), n)+(g/r)[:, None, None]*(Ro@(d-np.outer(n, n))); Sm = (Mm+Mm.transpose(0, 2, 1))/2; Hm = Sm-np.trace(Mm, axis1=1, axis2=2)[:, None, None]/3*d; Wm = (Mm-Mm.transpose(0, 2, 1))/2
                tot += wi*2*np.pi*(1.5*np.sum(Hm**2, (1, 2))+5/6*np.sum(Wm**2, (1, 2)))
            low = min(low, np.trapezoid(tot*r**2, r)/(5*np.pi/6*(a_-h)**3*(a_+3*h)))
check('Theorem 6: the same for maps with a twist', low >= 1, f'least ratio to the bound {low:.2f}')
F = np.diag([.6, 1.4, 1.4]); check('Theorem 6: torque is not zero for a radial map, zero for a similarity', np.linalg.norm(ideal(F)[6:]) > .1 and np.linalg.norm(ideal(.7*d)[6:]) < 1e-12)
X3 = sp.symbols('x1:4'); fs = [sp.Function(q)(*X3) for q in 'abcdef']; Phi = sp.Matrix([[fs[0], fs[3], fs[4]], [fs[3], fs[1], fs[5]], [fs[4], fs[5], fs[2]]]); L = sp.LeviCivita    # Beltrami stress functions
sig = sp.Matrix(3, 3, lambda i, j: sum(L(i, k, l)*L(j, m, n)*sp.diff(Phi[l, n], X3[k], X3[m]) for k in range(3) for l in range(3) for m in range(3) for n in range(3) if L(i, k, l)*L(j, m, n)))
Om = sp.Matrix(3, 3, lambda i, j: -sum(L(i, j, k)*sp.Symbol(f'w{k}') for k in range(3))); dP = Om*sig
check('Theorem 5: with initial stress in equilibrium, a rigid rotation is a static solution', sig.T == sig and all(sp.expand(sum(sp.diff(dP[i, j], X3[j]) for j in range(3))) == 0 for i in range(3)))
lam = 1.3; Mx = lambda n, g, gp, r: gp*np.outer(n, n)+g/r*(d-np.outer(n, n)); n = rng.normal(size=3); n /= np.linalg.norm(n); F = Mx(n, .3, 1.4, .7)
check('Theorem 9: fluid, radial map: no torque; map with a gradient that is not symmetric: torque', np.linalg.norm(ideal(F, lam, 0.)[6:]) < 1e-12 and np.linalg.norm(ideal(sample(), lam, 0.)[6:]) > 1e-3)
print('EXTENSIONS PASS')
