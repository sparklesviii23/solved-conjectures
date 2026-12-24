# Replay: OMP_NUM_THREADS=1 python3 -I r5_main_check.py > r5_main_check.log
# Round 5 (main) checks for part3_round5_main.md. Conventions of part3_round4.md:
#   omega(Y,Z) = g(JY,Z), (J alpha)(Y) = alpha(JY), d^c f = -J df, d^c theta := d(J theta),
#   Ric(mu) = -1/2 dd^c log(mu/|dz|^2), 2-forms stored as antisymmetric matrices A_ij = A(e_i,e_j).
#  Part A (exact, sympy): the sign lemmas of Section 1.
#     A1: for theta' = -d log psi, dd^c psi / psi = d(J theta') - theta' ^ J theta'    (Lemma R5.1)
#     A2: Ric(mu e^{2wg}) = Ric(mu) - w dd^c g and d^c(theta + dg) = d^c theta - dd^c g, so
#         Ric(mu e^{2wg}) - w d^c(theta+dg) = Ric(mu) - w d^c theta                      (Lemma R5.2)
#     A3: Ric(omega~) = 1/2 dd^c log |Omega~|^2_{omega~} for omega~ = dd^c psi, Omega~ = dz1^dz2   (Lemma R5.3)
#  Part B (numerical): the weighted Bochner identity (Prop. R5.5)
#         int |L_X J|^2 omega^n = 2 int delta^2 omega^n - 4 int Ric(omega)(X, JX) omega^n
#     on compact Hopf manifolds (C^n - 0)/<z -> e z>, n = 2, 3, for the LCK metrics
#     omega = e^f dd^c psi / psi with psi = |z|^2 (flat cover) and psi = |z|^2 + eps |z1|^2 (|z|^2-|z1|^2)/|z|^2
#     (non-flat cover), f = f(log|z|^2, |z1|^2/|z|^2) non-constant (so omega is neither Gauduchon nor
#     Vaisman and X is not holomorphic). Also re-checked on the same metrics: Lemma R4.5(i),(ii) and the
#     sign lemma A1 pointwise.
#  Part C (numerical): the combined identity (Prop. R5.6), which uses (H_a) with w = n/2 and
#     u = -log det_C(d d-bar psi) (the Hopf manifolds satisfy (H_a) with w = n/2):
#     int |L_XJ|^2 + (4w/n) int |Pi|^2 = (2 + 4w/n) int delta^2 - 4w(1-2/n) int |theta|^2 delta
#                                         + 2 int (Xu) delta - 2 int du(J[X,JX]).
#  Part D: sanity, Vaisman metric (psi = |z|^2, f = 0): L_XJ = 0, Pi = 0, delta = 0, Ric(X,JX) = 0.
#  Part E: homogeneous case of Prop. R5.5. On a unimodular Lie algebra with integrable J and an invariant
#     LCK structure (invariant metrics are Gauduchon, delta = 0, and every divergence of an invariant field
#     vanishes), the identity holds pointwise: |L_U J|^2 = -4 rho(U, JU), U = theta^#, with rho the
#     invariant Chern-Ricci form of liealg.py (calibrated so that the Hopf surface has a = -n/2, the
#     normalisation used here). Random LCK algebras from the solver of r4_check.py (dim 4 unimodular,
#     dim 4 solvable, dim 6 solvable), non-Vaisman ones included.
# All integrals: Gauss-Legendre on the fundamental domain 1 <= |z| <= e, reduced by the
# U(1) x U(n-1) symmetry to (rho, b), z1 = rho cos b, (z2..zn) = rho sin b (unit vector).
import itertools, numpy as np, sympy as sp

ok_all = True
def report(name, ok, extra=''):
    global ok_all
    ok_all &= bool(ok)
    print(('PASS ' if ok else 'FAIL ') + name + ('  [' + extra + ']' if extra else ''), flush=True)

def Jmat(n):
    J = sp.zeros(2*n, 2*n)
    for k in range(n):
        J[2*k+1, 2*k] = 1; J[2*k, 2*k+1] = -1          # J d/dx_k = d/dy_k
    return J

def dc(fun, xs, J):                                      # d^c f = -J df, as a row vector
    m = len(xs); return [-sum(sp.diff(fun, xs[a])*J[a, j] for a in range(m)) for j in range(m)]

def dform(beta, xs):                                     # d of a 1-form (row) -> antisymmetric matrix
    m = len(xs); return sp.Matrix(m, m, lambda i, j: sp.diff(beta[j], xs[i]) - sp.diff(beta[i], xs[j]))

def Jform(beta, J):                                      # (J beta)_j = beta(J e_j)
    m = len(beta); return [sum(beta[a]*J[a, j] for a in range(m)) for j in range(m)]

def wedge(a, b):
    m = len(a); return sp.Matrix(m, m, lambda i, j: a[i]*b[j] - a[j]*b[i])

# ---------------- Part A (exact) ----------------
x1, y1, x2, y2 = sp.symbols('x1 y1 x2 y2', real=True); xs = [x1, y1, x2, y2]; J2 = Jmat(2)
psi = (x1**2 + y1**2 + 2*x2**2 + 3*y2**2 + 1)*sp.exp(sp.Rational(1, 3)*x1*y2 + x2/5)
thp = [-sp.diff(sp.log(psi), v) for v in xs]
lhs = dform(dc(psi, xs, J2), xs)/psi
rhs = dform(Jform(thp, J2), xs) - wedge(thp, Jform(thp, J2))
report('A1: dd^c psi/psi = d(J theta\') - theta\' ^ J theta\', theta\' = -d log psi', sp.simplify(lhs - rhs) == sp.zeros(4, 4))
# A1': with this sign, d^c theta = dd^c log phi for theta = -d log phi (counter.md 0)
report('A1\': d(J theta\') = dd^c log psi', sp.simplify(dform(Jform(thp, J2), xs) - dform(dc(sp.log(psi), xs, J2), xs)) == sp.zeros(4, 4))
g_ = sp.Function('g')(*xs); m_ = sp.Function('m')(*xs); w_ = sp.symbols('w', positive=True)
th0 = [sp.Function('t%d' % i)(*xs) for i in range(4)]
Ric = lambda dens: -sp.Rational(1, 2)*dform(dc(sp.log(dens), xs, J2), xs)
dcth = lambda th: dform(Jform(th, J2), xs)
th1 = [th0[i] + sp.diff(g_, xs[i]) for i in range(4)]
e1 = Ric(sp.exp(m_)*sp.exp(2*w_*g_)) - (Ric(sp.exp(m_)) - w_*dform(dc(g_, xs, J2), xs))
e2 = dcth(th1) - (dcth(th0) - dform(dc(g_, xs, J2), xs))
report('A2: Ric(mu e^{2wg}) = Ric(mu) - w dd^c g and d^c(theta+dg) = d^c theta - dd^c g (so the factor is e^{+2wg})',
       sp.simplify(e1) == sp.zeros(4, 4) and sp.simplify(e2) == sp.zeros(4, 4))
e3 = Ric(sp.exp(m_)*sp.exp(-2*w_*g_)) - w_*dcth(th1) - (Ric(sp.exp(m_)) - w_*dcth(th0))
report('A2\': the factor e^{-2wg} does NOT give the identity (sign check)', sp.simplify(e3) != sp.zeros(4, 4))
# A3: Ric(omega~) = 1/2 dd^c log |dz1^dz2|^2_{omega~}; density of omega~^2 is Pf(W~), |Omega~|^2 ~ 1/Pf
psi3 = x1**2 + y1**2 + x2**2 + y2**2 + sp.Rational(1, 4)*(x1**2 + y1**2)**2
W3 = dform(dc(psi3, xs, J2), xs)
Pf = W3[0, 1]*W3[2, 3] - W3[0, 2]*W3[1, 3] + W3[0, 3]*W3[1, 2]
report('A3: Ric(dd^c psi) = (1/2) dd^c log |Omega~|^2_{dd^c psi}', sp.simplify(Ric(Pf) - sp.Rational(1, 2)*dform(dc(sp.log(1/Pf), xs, J2), xs)) == sp.zeros(4, 4))

# ---------------- Parts B, C, D (numerical) ----------------
def jets(expr, xs, order):
    """lambdified arrays of all partial derivatives up to `order` (full symmetric tensors)."""
    m = len(xs); out = []
    for k in range(order + 1):
        cache = {}
        for idx in itertools.combinations_with_replacement(range(m), k):
            cache[idx] = sp.diff(expr, *[xs[i] for i in idx]) if k else expr
        keys = list(cache); f = sp.lambdify(xs, [cache[q] for q in keys], 'numpy')
        out.append((keys, f))
    return out

def eval_jets(J_, pt, m):
    res = []
    for k, (keys, f) in enumerate(J_):
        vals = f(*pt); T = np.zeros((m,)*k) if k else None
        if k == 0:
            res.append(float(vals[0])); continue
        for q, v in zip(keys, vals):
            for p in set(itertools.permutations(q)):
                T[p] = v
        res.append(T)
    return res

def lck_case(n, psi_e, f_e, xs, NQ=36):
    m = 2*n; Jn = np.array(Jmat(n), dtype=float); w = n/2.0
    jp = jets(psi_e, xs, 4); jf = jets(f_e, xs, 3)
    gl, gw = np.polynomial.legendre.leggauss(NQ)
    rr = 1 + (np.e - 1)*(gl + 1)/2; wr = gw*(np.e - 1)/2
    bb = (np.pi/2)*(gl + 1)/2; wb = gw*(np.pi/2)/2
    acc = dict(LJ=0., d2=0., Ric=0., Pi2=0., gbr=0., dth=0., Xud=0., duJbr=0.)
    err = dict(A1=0., Pitr=0., PiB=0., psd=1e9)
    for ir, rho_ in enumerate(rr):
        for ib, b in enumerate(bb):
            pt = np.zeros(m); pt[0] = rho_*np.cos(b); pt[2] = rho_*np.sin(b)
            meas = rho_**(2*n - 1)*np.cos(b)*np.sin(b)**(2*n - 3)*wr[ir]*wb[ib]
            P0, P1, P2, P3, P4 = eval_jets(jp, pt, m); F0, F1, F2, F3 = eval_jets(jf, pt, m)
            Wt = -Jn @ P2 - P2 @ Jn                                   # dd^c psi
            dWt = [-Jn @ P3[:, :, k] - P3[:, :, k] @ Jn for k in range(m)]
            ddWt = [[-Jn @ P4[:, :, k, l] - P4[:, :, k, l] @ Jn for l in range(m)] for k in range(m)]
            c = np.exp(F0)/P0; dc_ = c*(F1 - P1/P0)
            W = c*Wt; dW = [dc_[k]*Wt + c*dWt[k] for k in range(m)]
            G = W @ Jn; Gi = np.linalg.inv(G)
            err['psd'] = min(err['psd'], np.linalg.eigvalsh((G + G.T)/2).min())
            th = -P1/P0 + F1                                          # theta = -d log phi, phi = psi e^{-f}
            dth = -P2/P0 + np.outer(P1, P1)/P0**2 + F2                # dth[i,k] = d_k theta_i (symmetric)
            X = Gi @ th
            DX = np.column_stack([-Gi @ (dW[k] @ Jn) @ X + Gi @ dth[:, k] for k in range(m)])  # DX[i,k] = d_k X^i
            Wti = np.linalg.inv(Wt)
            dlogdet = np.array([np.trace(Wti @ dWt[k]) for k in range(m)])
            dlogrho = n*(F1 - P1/P0) + 0.5*dlogdet
            delta = np.trace(DX) + X @ dlogrho
            LJ = Jn @ DX - DX @ Jn
            LJ2 = np.trace(Gi @ LJ.T @ G @ LJ)
            HL = n*(F2 - P2/P0 + np.outer(P1, P1)/P0**2) + 0.5*np.array(
                [[np.trace(Wti @ ddWt[k][l]) - np.trace(Wti @ dWt[k] @ Wti @ dWt[l]) for l in range(m)] for k in range(m)])
            R = 0.5*(Jn @ HL + HL @ Jn)                               # Ric(omega) = -1/2 dd^c log rho
            JX = Jn @ X
            ric = X @ R @ JX
            XdW = sum(X[k]*dW[k] for k in range(m))
            Pi = XdW + DX.T @ W + W @ DX                              # L_X omega, directly
            Pi2 = 0.5*np.trace(Gi @ Pi @ Gi @ Pi.T)
            br = Jn @ DX @ X - DX @ JX                                # [X, JX] = D(JX) X - DX (JX)
            gbr = JX @ G @ br
            th2 = th @ Gi @ th
            du = -0.5*dlogdet                                         # u = -log det_C(dd-bar psi) + const
            # Lemma R4.5(i) and the sign lemma A1, pointwise
            Jth = Jn.T @ th                                           # (J theta)_j = sum_a theta_a J_aj
            dJth = dth @ Jn - (dth @ Jn).T
            B = dJth - (np.outer(th, Jth) - np.outer(Jth, th))
            phi = P0*np.exp(-F0); dphi = np.exp(-F0)*(P1 - P0*F1)
            D2phi = np.exp(-F0)*(P2 - np.outer(P1, F1) - np.outer(F1, P1) - P0*F2 + P0*np.outer(F1, F1))
            ddcphi = -Jn @ D2phi - D2phi @ Jn
            err['A1'] = max(err['A1'], np.abs(ddcphi/phi - B).max())
            err['PiB'] = max(err['PiB'], np.abs(Pi - (th2*W - B)).max())
            trPi = 0.5*np.trace(Pi @ Jn @ Gi)                         # tr alpha = sum_k alpha(e_k, J e_k), unitary basis
            err['Pitr'] = max(err['Pitr'], abs(trPi - delta))
            dens = c**n*np.sqrt(np.linalg.det(Wt))*meas
            acc['LJ'] += LJ2*dens; acc['d2'] += delta**2*dens; acc['Ric'] += ric*dens
            acc['Pi2'] += Pi2*dens; acc['gbr'] += gbr*dens; acc['dth'] += th2*delta*dens
            acc['Xud'] += (du @ X)*delta*dens; acc['duJbr'] += (du @ (Jn @ br))*dens
    return acc, err

def run(label, n, psi_e, f_e, xs, check_C=True):
    acc, err = lck_case(n, psi_e, f_e, xs)
    w = n/2.0
    sc = max(1.0, abs(acc['LJ']), abs(acc['d2']))
    b_l, b_r = acc['LJ'], 2*acc['d2'] - 4*acc['Ric']
    report('B: %s  int|L_XJ|^2 = 2 int delta^2 - 4 int Ric(X,JX)' % label, abs(b_l - b_r) < 1e-8*sc and err['psd'] > 0,
           'lhs %.10f rhs %.10f; int|L_XJ|^2 %.4f, int delta^2 %.4f, min eig g %.2e' % (b_l, b_r, acc['LJ'], acc['d2'], err['psd']))
    r_l, r_r = acc['Pi2'], n*acc['gbr'] + acc['d2'] + 2*acc['dth']
    report('B: %s  Lemma R4.5(ii), Pi = |theta|^2 omega - B, tr Pi = delta, sign lemma A1' % label,
           abs(r_l - r_r) < 1e-8*max(1, abs(r_l)) and max(err['A1'], err['PiB'], err['Pitr']) < 1e-8,
           'lhs %.10f rhs %.10f; pointwise errs %.1e %.1e %.1e' % (r_l, r_r, err['A1'], err['PiB'], err['Pitr']))
    if check_C:
        c_l = acc['LJ'] + 4*w/n*acc['Pi2']
        c_r = (2 + 4*w/n)*acc['d2'] - 4*w*(1 - 2.0/n)*acc['dth'] + 2*acc['Xud'] - 2*acc['duJbr']
        report('C: %s  combined identity (Prop. R5.6), w = n/2' % label, abs(c_l - c_r) < 1e-8*max(1, abs(c_l)),
               'lhs %.10f rhs %.10f; du-terms %.4f %.4f' % (c_l, c_r, acc['Xud'], acc['duJbr']))
    return acc

X2 = sp.symbols('a1 b1 a2 b2', real=True)
X3 = sp.symbols('a1 b1 a2 b2 a3 b3', real=True)
def data(xs_, n):
    s = sum(v**2 for v in xs_); s1 = xs_[0]**2 + xs_[1]**2
    r = sp.log(s); t = s1/s
    f = sp.Rational(3, 10)*sp.sin(sp.pi*r) + sp.Rational(1, 5)*t*sp.cos(sp.pi*r) + sp.Rational(1, 10)*t**2
    return s, s + sp.Rational(3, 10)*s1*(s - s1)/s, f
s2, ps2, f2 = data(X2, 2); s3, ps3, f3 = data(X3, 3)
run('n=2, flat cover, f(r,t)', 2, s2, f2, X2)
run('n=2, non-flat cover, f = 0', 2, ps2, sp.Integer(0), X2)
run('n=2, non-flat cover, f(r,t)', 2, ps2, f2, X2)
run('n=3, flat cover, f(r,t)', 3, s3, f3, X3)
run('n=3, non-flat cover, f(r,t)', 3, ps3, f3, X3)
acc = run('n=3, Vaisman (psi=|z|^2, f=0)', 3, s3, sp.Integer(0), X3, check_C=False)
report('D: Vaisman sanity: int|L_XJ|^2 = int|Pi|^2 = int delta^2 = int Ric(X,JX) = 0',
       max(abs(acc['LJ']), abs(acc['Pi2']), abs(acc['d2']), abs(acc['Ric'])) < 1e-10,
       'max %.1e' % max(abs(acc['LJ']), abs(acc['Pi2']), abs(acc['d2']), abs(acc['Ric'])))

# ---------------- Part E (homogeneous) ----------------
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as Lg
from scipy.optimize import least_squares
def lck_solutions(m, N, solv, seed):
    J = Lg.Jmat(m); W = Lg.omega(m)
    pairs = [(i, j) for i in range(m) for j in range(i+1, m)]; nC = len(pairs)*m
    def unpack(x):
        C = np.zeros((m, m, m))
        for p, (i, j) in enumerate(pairs):
            C[i, j] = x[p*m:(p+1)*m]; C[j, i] = -x[p*m:(p+1)*m]
        return C, x[nC:nC+m]
    def resid(x):
        C, th = unpack(x)
        r = [Lg.jacobi(C), Lg.nijenhuis(C, J), np.einsum('ijj->i', C),
             np.einsum('ijk,k->ij', C, th).ravel(), (Lg.d2(C, W) - Lg.wedge12(th, W)).ravel(),
             [np.sum(th**2) - 1.0]]
        if solv: r.append(Lg.killing_solv(C))
        return np.concatenate([np.ravel(t) for t in r])
    rng = np.random.default_rng(seed); out = []
    for _ in range(N):
        sol = least_squares(resid, rng.normal(size=nC + m), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
        if np.linalg.norm(resid(sol.x)) < 1e-9:
            out.append(unpack(sol.x))
    return out
for (m, N, solv, seed) in [(4, 6, 0, 1), (4, 6, 1, 2), (6, 4, 1, 3)]:
    J = Lg.Jmat(m); sols = lck_solutions(m, N, solv, seed); worst = 0.0; nontriv = 0
    for C, th in sols:
        U = th.copy(); A = Lg.ad(C, U)
        LJ = A @ J - J @ A                                   # (L_U J)Y = [U, JY] - J[U, Y]
        lhs = np.sum(LJ**2); rhs = -4.0*(U @ Lg.rho(C) @ (J @ U))
        worst = max(worst, abs(lhs - rhs)); nontriv += lhs > 1e-6
    report('E: homogeneous |L_UJ|^2 = -4 rho(U,JU), m=%d solv=%d (%d LCK algebras, %d with L_UJ != 0)' % (m, solv, len(sols), nontriv),
           len(sols) > 0 and worst < 1e-8, 'max err %.1e' % worst)

print('ALL PASS' if ok_all else 'SOME FAIL')
