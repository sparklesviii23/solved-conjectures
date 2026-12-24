# Replay: OMP_NUM_THREADS=1 python3 -I r4_check.py > r4_check.log
# Round 4 checks (part3_round4.md).
#  Part A: Lemma R4.5 identity, homogeneous case. For an invariant LCK structure on a unimodular Lie
#          algebra (invariant metrics are Gauduchon there), with U = theta^#:
#              |L_U omega|^2 = n g(JU, [U, JU])   pointwise,
#          on LCK algebras produced by the solver of search_free.py (dim 4 unimodular, dim 6 solvable).
#  Part B: Lemma R4.5 identity, non-homogeneous case, on conformal changes omega = e^f omega_V of the
#          standard Vaisman metric of the Hopf manifold (C^n minus 0)/<e>, n = 2 (f depends on log|z|^2
#          and |z1|^2/|z|^2) and n = 3 (f depends on log|z|^2):
#              int |Pi|^2 = n int g(JX,[X,JX]) + int delta (delta + 2|theta|^2),
#              Pi = L_X omega (computed by Cartan's formula), delta = div_{omega^n} X, X = theta^#,
#          and the trace identity tr Pi = delta. All integrals against omega^n over a fundamental domain.
#  Part C (added after the round 4 check, a separate check (not included)): the matrix identities of the
#          corrected proof of Prop. R4.3'' (exact, sympy). D = P diag(mu1, mu1, mu2) P^{-1}
#          (diagonalisable, not diagonal, repeated eigenvalue), A1, A2 = P blockdiag(B_i, c_i) P^{-1}
#          in its non-abelian commutant with [A1, A2] = 0. Spectral projections P_j as polynomials
#          in D; D' = sum Re(mu_j) P_j, D'' = D - D'. Checks: [D', D] = [D', A_i] = [D'', A_i] = 0,
#          exp(sD') = f^k exp((s-k)D') exp(-kD'') with f = exp(D), and exp(isD'), exp(-kD'') act by
#          unimodular scalars on the eigenspaces of D (so lie in the compact torus K).
#          This checks the linear algebra only; the proof is analytic.
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L
from scipy.optimize import least_squares
from scipy import integrate
import sympy as sp

ok_all = True
def report(name, ok, extra=''):
    global ok_all
    ok_all &= bool(ok)
    print('%-70s %s %s' % (name, 'PASS' if ok else 'FAIL', extra))

# ---------------- Part A ----------------
def lck_solutions(m, N, solv, seed):
    J = L.Jmat(m); W = L.omega(m)
    pairs = [(i, j) for i in range(m) for j in range(i+1, m)]; nC = len(pairs)*m
    def unpack(x):
        C = np.zeros((m, m, m))
        for p, (i, j) in enumerate(pairs):
            C[i, j] = x[p*m:(p+1)*m]; C[j, i] = -x[p*m:(p+1)*m]
        return C, x[nC:nC+m]
    def resid(x):
        C, th = unpack(x)
        r = [L.jacobi(C), L.nijenhuis(C, J), np.einsum('ijj->i', C),
             np.einsum('ijk,k->ij', C, th).ravel(), (L.d2(C, W) - L.wedge12(th, W)).ravel(),
             [np.sum(th**2) - 1.0]]
        if solv: r.append(L.killing_solv(C))
        return np.concatenate([np.ravel(t) for t in r])
    rng = np.random.default_rng(seed); out = []
    for s in range(N):
        sol = least_squares(resid, rng.normal(size=nC + m), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
        if np.linalg.norm(resid(sol.x)) < 1e-9:
            out.append(unpack(sol.x))
    return out

for (m, N, solv, seed) in [(4, 6, 0, 1), (4, 6, 1, 2), (6, 4, 1, 3), (6, 3, 0, 4)]:
    J = L.Jmat(m); W = L.omega(m); n = m // 2
    sols = lck_solutions(m, N, solv, seed); worst = 0.0; nontriv = 0
    for C, th in sols:
        U = th.copy(); A = L.ad(C, U)                      # column j = [U, e_j]
        Pi = -(A.T @ W + W @ A)                             # (L_U omega)(e_i, e_j)
        lhs = 0.5*np.sum(Pi**2)
        rhs = n * (J @ U) @ L.br(C, U, J @ U)
        worst = max(worst, abs(lhs - rhs)); nontriv += lhs > 1e-6
    report('A: |L_U omega|^2 = n g(JU,[U,JU]), m=%d solv=%d (%d LCK algebras, %d non-Vaisman)'
           % (m, solv, len(sols), nontriv), len(sols) > 0 and worst < 1e-8, 'max err %.1e' % worst)

# ---------------- Part B ----------------
def hopf_identity(n, fexpr, coords, sample_point, measure, ranges):
    """Return (int|Pi|^2, n int g(JX,[X,JX]), int delta(delta+2|theta|^2), max|tr Pi - delta|)."""
    xs = coords; m = 2*n
    psi = sum(v**2 for v in xs)
    h = fexpr - sp.log(psi)                                  # omega = e^h omega_0, theta = dh
    th = [sp.diff(h, v) for v in xs]
    Jm = sp.zeros(m, m)
    for k in range(n):
        Jm[2*k+1, 2*k] = 1; Jm[2*k, 2*k+1] = -1          # J d/dx_k = d/dy_k
    W0 = sp.zeros(m, m)
    for k in range(n):
        W0[2*k, 2*k+1] = 1; W0[2*k+1, 2*k] = -1
    e = sp.exp(h)
    X = sp.Matrix([sp.exp(-h)*t for t in th])               # theta^# for g = e^h g_E
    JX = Jm*X
    W = e*W0
    iXw = (X.T*W)                                           # row: (i_X omega)_j = omega(X, e_j)
    d_iXw = sp.Matrix(m, m, lambda i, j: sp.diff(iXw[j], xs[i]) - sp.diff(iXw[i], xs[j]))
    thX = sum(th[i]*X[i] for i in range(m))
    wedge = sp.Matrix(m, m, lambda i, j: th[i]*iXw[j] - th[j]*iXw[i])
    Pi = d_iXw + thX*W - wedge                              # Cartan: L_X w = d i_X w + i_X(theta^w)
    rho = e**n
    delta = sum(sp.diff(rho*X[i], xs[i]) for i in range(m))/rho
    norm2 = sp.Rational(1, 2)*sp.exp(-2*h)*sum(Pi[i, j]**2 for i in range(m) for j in range(m))
    trPi = sum(Pi[2*k, 2*k+1] for k in range(n))*sp.exp(-h)
    br = sp.Matrix([sum(X[j]*sp.diff(JX[i], xs[j]) - JX[j]*sp.diff(X[i], xs[j]) for j in range(m)) for i in range(m)])
    gJXbr = e*sum(JX[i]*br[i] for i in range(m))
    th2 = sp.exp(-h)*sum(t**2 for t in th)
    F = [sp.lambdify(xs, q, 'numpy') for q in (norm2, gJXbr, delta*(delta + 2*th2), trPi - delta, rho)]
    def integrand(k, *par):
        p = sample_point(*par)
        return F[k](*p)*F[4](*p)*measure(*par)
    vals = [integrate.nquad(lambda *par, k=k: integrand(k, *par), ranges, opts={'epsabs': 1e-11, 'epsrel': 1e-10})[0]
            for k in range(3)]
    # trace identity at a few sample points
    rng = np.random.default_rng(0); errs = []
    for _ in range(5):
        par = [rng.uniform(a, b) for (a, b) in ranges]
        errs.append(abs(F[3](*sample_point(*par))))
    return vals[0], n*vals[1], vals[2], max(errs)

x1, y1, x2, y2, x3, y3 = sp.symbols('x1 y1 x2 y2 x3 y3', real=True)
# n = 2: f(r, t), r = log|z|^2 (period 2 for z -> e z), t = |z1|^2/|z|^2
c2 = [x1, y1, x2, y2]; ps2 = sum(v**2 for v in c2); r2 = sp.log(ps2); t2 = (x1**2 + y1**2)/ps2
f2 = sp.Rational(3, 10)*sp.sin(sp.pi*r2) + sp.Rational(1, 5)*t2*sp.cos(sp.pi*r2) + sp.Rational(1, 10)*t2**2
sp2 = lambda rho_, b: (rho_*np.cos(b), 0.0, rho_*np.sin(b), 0.0)
meas2 = lambda rho_, b: rho_**3*np.sin(b)*np.cos(b)*(2*np.pi)**2
v = hopf_identity(2, f2, c2, sp2, meas2, [(1.0, np.e), (0.0, np.pi/2)])
report('B: n=2 int|Pi|^2 = n int g(JX,[X,JX]) + int delta(delta+2|theta|^2)',
       abs(v[0] - v[1] - v[2]) < 1e-7*max(1, abs(v[0])) and v[3] < 1e-9,
       'lhs %.10f rhs %.10f (%.10f + %.10f), |trPi-delta| %.1e' % (v[0], v[1] + v[2], v[1], v[2], v[3]))
# n = 3: f(r)
c3 = [x1, y1, x2, y2, x3, y3]; ps3 = sum(v_**2 for v_ in c3); r3 = sp.log(ps3)
f3 = sp.Rational(3, 10)*sp.sin(sp.pi*r3) + sp.Rational(1, 5)*sp.cos(2*sp.pi*r3)
sp3 = lambda rho_: (rho_, 0.0, 0.0, 0.0, 0.0, 0.0)
meas3 = lambda rho_: rho_**5*np.pi**3                     # vol(S^5) = pi^3
v = hopf_identity(3, f3, c3, sp3, meas3, [(1.0, np.e)])
report('B: n=3 int|Pi|^2 = n int g(JX,[X,JX]) + int delta(delta+2|theta|^2)',
       abs(v[0] - v[1] - v[2]) < 1e-7*max(1, abs(v[0])) and v[3] < 1e-9,
       'lhs %.10f rhs %.10f (%.10f + %.10f), |trPi-delta| %.1e' % (v[0], v[1] + v[2], v[1], v[2], v[3]))
# sanity: f = 0 is Vaisman, Pi = 0
v = hopf_identity(3, sp.Integer(0), c3, sp3, meas3, [(1.0, np.e)])
report('B: n=3, f = 0 (Vaisman): Pi = 0, delta = 0', abs(v[0]) < 1e-12 and abs(v[2]) < 1e-12, 'int|Pi|^2 %.1e' % v[0])

# ---------------- Part C ----------------
s_ = sp.symbols('s', real=True)
Pm = sp.Matrix([[1, 2, 0], [0, 1, 1], [1, 0, 1]])
Pi_ = Pm.inv()
mu1, mu2 = -1 + 2*sp.I, sp.Rational(-1, 2) - sp.Rational(3, 2)*sp.I
Dm = Pm * sp.diag(mu1, mu1, mu2) * Pi_
I3 = sp.eye(3)
P1 = (Dm - mu2*I3) / (mu1 - mu2); P2 = (Dm - mu1*I3) / (mu2 - mu1)      # polynomials in D
Dp = sp.re(mu1)*P1 + sp.re(mu2)*P2; Dpp = Dm - Dp
B1 = sp.Matrix([[2, 1], [0, 3]]); B2 = B1**2 - 4*B1                       # [B1, B2] = 0, B1 not scalar
A1 = Pm * sp.diag(B1, 5) * Pi_; A2 = Pm * sp.diag(B2, -1) * Pi_
Z3 = sp.zeros(3, 3)
comm = lambda X, Y: sp.simplify(X*Y - Y*X)
report('C: D diagonalisable, not diagonal; [A1, A2] = 0; [A1, D] = [A2, D] = 0',
       Dm.is_diagonalizable() and not Dm.is_diagonal() and comm(A1, A2) == Z3 and comm(A1, Dm) == Z3
       and comm(A2, Dm) == Z3)
report("C: [D', D] = [D', A_i] = [D'', A_i] = 0, D = D' + D''",
       all(comm(X, Y) == Z3 for X in (Dp, Dpp) for Y in (Dm, A1, A2)) and sp.simplify(Dp + Dpp - Dm) == Z3)
ok_eig = (sp.simplify(Dp*Pm - Pm*sp.diag(sp.re(mu1), sp.re(mu1), sp.re(mu2))) == Z3
          and sp.simplify(Dpp*Pm - Pm*sp.diag(sp.I*sp.im(mu1), sp.I*sp.im(mu1), sp.I*sp.im(mu2))) == Z3)
report("C: D' acts by Re(mu_j), D'' by i Im(mu_j) on the eigenspaces (exp(isD'), exp(-kD'') in K)", ok_eig)
expm_ = lambda X: sp.simplify(X.exp())
f = expm_(Dm)
k = 3
lhs = expm_(s_*Dp)
rhs = (f**k) * expm_((s_ - k)*Dp) * expm_(-k*Dpp)
report("C: exp(sD') = f^k exp((s-k)D') exp(-kD''), k = 3, s symbolic", sp.simplify(lhs - rhs) == Z3)
ev = [sp.simplify(sp.Abs(sp.exp(sp.I*s_*sp.re(m)))) for m in (mu1, mu2)] + \
     [sp.simplify(sp.Abs(sp.exp(-k*sp.I*sp.im(m)))) for m in (mu1, mu2)]
report("C: eigenvalues of exp(isD') and exp(-kD'') have modulus 1", all(e == 1 for e in ev), str(ev))

print('ALL PASS' if ok_all else 'SOME FAIL')
