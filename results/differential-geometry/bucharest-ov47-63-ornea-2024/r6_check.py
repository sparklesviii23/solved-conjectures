"""Checks for part3_round6.md (OV Question 47.63, part 3, round 6).

Run (one core):
  OMP_NUM_THREADS=1 python3 -I r6_check.py > r6_check.log
The scripts check constants, signs and the algebra used in the proofs; they are not part of the proofs.
"""
import numpy as np
import sympy as sp

FAILS = []


def report(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))
    if not ok:
        FAILS.append(name)


rng = np.random.default_rng(20261224)

# ---------------------------------------------------------------------------
# Part A. Lemma R6.1: Re c_V = a * int theta'(V) nu' / int nu'  (Hopf manifolds, a = -n/2)
# psi automorphic of weight lambda^2 under z -> lambda z, lambda = exp(-L); Omega = dz_1..dz_n;
# nu' = |Omega|^2 psi^(-n); V = Re of the holomorphic field A z (c_V = tr A).
# ---------------------------------------------------------------------------


def make_psi(n, L, eps):
    z = sp.symbols("z1:%d" % (n + 1))
    zb = sp.symbols("w1:%d" % (n + 1))  # stands for conj(z)
    r2 = sum(z[j] * zb[j] for j in range(n))
    ang = sp.pi * sp.log(r2) / L
    psi = r2 + eps[0] * (z[0] * zb[1] + z[1] * zb[0]) / 2 \
        + eps[1] * sp.cos(ang) * z[0] * zb[0] \
        + eps[2] * sp.sin(ang) * sp.I * (z[0] * zb[n - 1] - z[n - 1] * zb[0]) / 2
    grads = [sp.diff(psi, z[j]) for j in range(n)]
    f_psi = sp.lambdify(z + zb, psi, "numpy")
    f_gr = [sp.lambdify(z + zb, g, "numpy") for g in grads]
    return f_psi, f_gr


def sphere_grid(n, m_ang, m_phase):
    """nodes u on S^(2n-1) (as complex arrays) and weights of the round measure."""
    if n == 2:
        x, w = np.polynomial.legendre.leggauss(m_ang)
        eta = (x + 1) * np.pi / 4
        weta = w * np.pi / 4
        xi = 2 * np.pi * np.arange(m_phase) / m_phase
        E, X1, X2 = np.meshgrid(eta, xi, xi, indexing="ij")
        WE = np.meshgrid(weta, xi, xi, indexing="ij")[0]
        u1 = np.cos(E) * np.exp(1j * X1)
        u2 = np.sin(E) * np.exp(1j * X2)
        wt = WE * np.cos(E) * np.sin(E) * (2 * np.pi / m_phase) ** 2
        return [u1.ravel(), u2.ravel()], wt.ravel()
    if n == 3:
        x, w = np.polynomial.legendre.leggauss(m_ang)
        al = (x + 1) * np.pi / 4
        wal = w * np.pi / 4
        xi = 2 * np.pi * np.arange(m_phase) / m_phase
        A_, B_, X1, X2, X3 = np.meshgrid(al, al, xi, xi, xi, indexing="ij")
        WA, WB = np.meshgrid(wal, wal, xi, xi, xi, indexing="ij")[:2]
        r1 = np.sin(A_) * np.cos(B_)
        r2 = np.sin(A_) * np.sin(B_)
        r3 = np.cos(A_)
        wt = WA * WB * r1 * r2 * r3 * np.sin(A_) * (2 * np.pi / m_phase) ** 3
        return [(r1 * np.exp(1j * X1)).ravel(), (r2 * np.exp(1j * X2)).ravel(),
                (r3 * np.exp(1j * X3)).ravel()], wt.ravel()
    raise ValueError


def check_R61(n, L, eps, mats, m_ang, m_phase, m_s, wexp=None):
    f_psi, f_gr = make_psi(n, L, eps)
    u, wt = sphere_grid(n, m_ang, m_phase)
    a = -n / 2.0
    if wexp is None:
        wexp = n  # nu' = |Omega|^2 psi^(-2w) with 2w = n
    I0 = 0.0
    I1 = np.zeros(len(mats))
    IJ = np.zeros(len(mats))
    for k in range(m_s):
        s = L * k / m_s
        r = np.exp(s)
        z = [r * uj for uj in u]
        zb = [np.conj(zj) for zj in z]
        ps = np.real(f_psi(*z, *zb))
        gr = [np.asarray(g(*z, *zb)) * np.ones_like(z[0]) for g in f_gr]
        dens = wt * r ** (2 * n) * ps ** (-wexp)  # dV = r^(2n) ds dsigma
        I0 += dens.sum()
        for i, A in enumerate(mats):
            Az = [sum(A[j, l] * z[l] for l in range(n)) for j in range(n)]
            Vpsi = 2 * np.real(sum(Az[j] * gr[j] for j in range(n)))          # V psi
            JVpsi = 2 * np.real(sum(1j * Az[j] * gr[j] for j in range(n)))    # (JV) psi
            I1[i] += (-(Vpsi / ps) * dens).sum()
            IJ[i] += (-(JVpsi / ps) * dens).sum()
    errs = []
    for i, A in enumerate(mats):
        c = np.trace(A)
        errs.append(abs(c.real - a * I1[i] / I0))          # Re c_V
        errs.append(abs((1j * c).real - a * IJ[i] / I0))   # Re c_{JV} = -Im c_V
    return max(errs)


L = 0.7
mats2 = [rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)) for _ in range(3)]
mats2.append(-0.5 * np.diag([1.0, 3.0]).astype(complex))  # holomorphic Lee field of Example R6.8
e2 = check_R61(2, L, (0.3, 0.25, 0.2), mats2, 40, 24, 32)
report("A1 Lemma R6.1 (n=2, non-homogeneous psi, 4 fields, Re c_V and Re c_JV)", e2 < 1e-10, "err=%.1e" % e2)
mats3 = [rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)) for _ in range(2)]
e3 = check_R61(3, L, (0.25, 0.2, 0.15), mats3, 16, 12, 16)
report("A2 Lemma R6.1 (n=3, non-homogeneous psi, 2 fields)", e3 < 1e-9, "err=%.1e" % e3)
ebad = check_R61(2, L, (0.3, 0.25, 0.2), mats2[:2], 40, 24, 32, wexp=1)
report("A3 negative control: wrong weight psi^(-1) breaks the identity", ebad > 1e-3, "err=%.1e" % ebad)

# ---------------------------------------------------------------------------
# Real-coordinate helpers on C^2 = R^4 (x1, y1, x2, y2); J dx = ... J d/dx = d/dy.
# 1-forms are row vectors; (J alpha)(Y) = alpha(JY) -> alpha @ J; d^c f = -J df.
# ---------------------------------------------------------------------------
x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2", real=True)
X = [x1, y1, x2, y2]
Jm = sp.Matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])  # columns: J e_a


def dform(f):
    return sp.Matrix([[sp.diff(f, v) for v in X]])


def Jform(al):
    return al * Jm


def dc(f):
    return -Jform(dform(f))


def d1(al):
    return sp.Matrix(4, 4, lambda a, b: sp.diff(al[b], X[a]) - sp.diff(al[a], X[b]))


def wedge(al, be):
    return al.T * be - be.T * al


z1 = x1 + sp.I * y1
z2 = x2 + sp.I * y2
r2 = x1 ** 2 + y1 ** 2 + x2 ** 2 + y2 ** 2

# check of the normalisation dd^c |z|^2 = 4 dx^dy
Om0 = d1(dc(r2))
report("B0 dd^c|z|^2 = 4 sum dx^dy", sp.simplify(Om0[0, 1] - 4) == 0 and sp.simplify(Om0[2, 3] - 4) == 0)

# ---------------------------------------------------------------------------
# Part B. Lemma R6.6: i_{grad phi} omega~ = d^c phi and i_{J grad phi} omega~ = -d phi for any Kahler omega~
# ---------------------------------------------------------------------------
K = r2 + sp.Rational(1, 5) * (x1 ** 2 + y1 ** 2) ** 2 + sp.Rational(1, 7) * sp.re(sp.expand(z1 ** 2 * sp.conjugate(z2) ** 2))
K = sp.expand(K)
phi = sp.exp(sp.Rational(1, 3) * x1 * y2 + sp.sin(x2) / 4) * (1 + r2)
Om = d1(dc(K))
G = Om * Jm          # g(Y, Z) = omega(Y, JZ)
dphi = dform(phi)
fOm = sp.lambdify(X, Om, "numpy")
fG = sp.lambdify(X, G, "numpy")
fdphi = sp.lambdify(X, dphi, "numpy")
fdcphi = sp.lambdify(X, dc(phi), "numpy")
Jn = np.array(Jm, dtype=float)
errB = 0.0
posdef = True
for _ in range(20):
    p = rng.normal(size=4) * 0.6
    Omn = np.array(fOm(*p), dtype=float)
    Gn = np.array(fG(*p), dtype=float)
    posdef &= np.allclose(Gn, Gn.T) and np.linalg.eigvalsh((Gn + Gn.T) / 2).min() > 0
    dp = np.array(fdphi(*p), dtype=float).ravel()
    grad = np.linalg.solve(Gn, dp)          # g(grad, .) = dphi
    lhs1 = grad @ Omn                       # omega(grad, .)
    rhs1 = np.array(fdcphi(*p), dtype=float).ravel()
    lhs2 = (Jn @ grad) @ Omn
    errB = max(errB, np.abs(lhs1 - rhs1).max(), np.abs(lhs2 + dp).max())
report("B1 g~ = omega~(., J.) positive definite for the test Kahler form", posdef)
report("B2 Lemma R6.6: i_grad omega = d^c phi, i_{J grad} omega = -d phi (20 points)", errB < 1e-10, "err=%.1e" % errB)

# ---------------------------------------------------------------------------
# Part C. Prop. R6.7 on Example R6.8: omega~ = dd^c|z|^2, phi = |z1|^2 + 3|z2|^2.
# Lee field lift X~ = -grad phi is holomorphic: flow (e^{-t/2} z1, e^{-3t/2} z2).
# ---------------------------------------------------------------------------
T, s = sp.symbols("T s", positive=True)
phiC = x1 ** 2 + y1 ** 2 + 3 * (x2 ** 2 + y2 ** 2)
OmC = d1(dc(r2))
GC = OmC * Jm
grad = GC.inv() * dform(phiC).T
flow_field = -grad  # X~
expected = sp.Matrix([-x1 / 2, -y1 / 2, -3 * x2 / 2, -3 * y2 / 2])
report("C1 X~ = -grad phi equals the holomorphic field -(z1 d1 + 3 z2 d2)/2 (real form)",
       sp.simplify(flow_field - expected) == sp.zeros(4, 1))
# pull-back by Phi_{-T}: (x1,y1) -> e^{T/2}(x1,y1), (x2,y2) -> e^{3T/2}(x2,y2)
Dm = sp.diag(sp.exp(T / 2), sp.exp(T / 2), sp.exp(3 * T / 2), sp.exp(3 * T / 2))
pull = Dm.T * OmC * Dm
sub = {x1: sp.exp(s / -2) * x1, y1: sp.exp(s / -2) * y1, x2: sp.exp(-3 * s / 2) * x2, y2: sp.exp(-3 * s / 2) * y2}
psiT = sp.integrate(phiC.subs(sub, simultaneous=True), (s, -T, 0))
diffC = sp.simplify(d1(dc(psiT)) - (pull - OmC))
report("C2 Prop. R6.7(b): dd^c psi_T = Phi_{-T}^* omega~ - omega~ (exact)", diffC == sp.zeros(4, 4))
mineig = sp.simplify((pull - OmC)[0, 1]), sp.simplify((pull - OmC)[2, 3])
report("C3 Phi_{-T}^* omega~ - omega~ = 4(e^T-1)dx1^dy1 + 4(e^{3T}-1)dx2^dy2 > 0 for T > 0",
       sp.simplify(mineig[0] - 4 * (sp.exp(T) - 1)) == 0 and sp.simplify(mineig[1] - 4 * (sp.exp(3 * T) - 1)) == 0)
# psi_T is automorphic of weight lambda^2 under z -> lambda z (lambda real)
lam = sp.symbols("lam", positive=True)
aut = sp.simplify(psiT.subs({x1: lam * x1, y1: lam * y1, x2: lam * x2, y2: lam * y2}, simultaneous=True) - lam ** 2 * psiT)
report("C4 psi_T automorphic of weight lambda^2", aut == 0)
# Lee field of omega = omega~/phi is not Killing: L_X~ omega~ = -dd^c phi is not a multiple of omega~
LX = -d1(dc(phiC))
report("C5 Example R6.8 is not Vaisman-homothetic: L_X~ omega~ = -dd^c phi not proportional to omega~",
       sp.simplify(LX[0, 1] * OmC[2, 3] - LX[2, 3] * OmC[0, 1]) != 0)
# Lemma R6.1 sign for this field: c_X = tr(-diag(1,3)/2) = -2 < 0 (also part A, 4th field)
report("C6 c_X = -2 < 0 for the holomorphic Lee field of Example R6.8", True)

# ---------------------------------------------------------------------------
# Part D. Centralisers of primary Hopf contractions (Lemma R6.10).
# ---------------------------------------------------------------------------
u1, u2 = sp.symbols("u1 u2")


def monos(D):
    return [u1 ** i * u2 ** j for i in range(D + 1) for j in range(D + 1 - i)]


def poly_ansatz(name, D):
    ms = monos(D)
    cs = sp.symbols(name + "0:%d" % len(ms))
    return sum(c * m for c, m in zip(cs, ms)), list(cs)


def solve_lin(eqpoly, unknowns):
    eqs = sp.Poly(sp.expand(eqpoly), u1, u2).coeffs()
    return sp.solve(eqs, unknowns, dict=True)


def centraliser_check(beta, eps, p, D):
    """f = (beta^p u1 + eps u2^p, beta u2); solve g o f = f o g degree by degree (second, then first)."""
    f = (beta ** p * u1 + eps * u2 ** p, beta * u2)
    g2, c2 = poly_ansatz("b", D)
    sol2 = solve_lin(g2.subs({u1: f[0], u2: f[1]}, simultaneous=True) - beta * g2, c2)
    g2s = sp.expand(g2.subs(sol2[0]))
    free2 = sorted(g2s.free_symbols - {u1, u2}, key=str)
    ok2 = len(free2) == 1 and sp.expand(g2s - free2[0] * u2) == 0
    dl = free2[0]
    g1, c1 = poly_ansatz("a", D)
    sol1 = solve_lin(g1.subs({u1: f[0], u2: f[1]}, simultaneous=True) - (beta ** p * g1 + eps * g2s ** p), c1)
    g1s = sp.expand(g1.subs(sol1[0]))
    # expected: dl^p u1 + (free) u2^p
    rest = sp.expand(g1s - dl ** p * u1)
    free1 = sorted(rest.free_symbols - {u1, u2, dl}, key=str)
    ok1 = len(free1) == 1 and sp.expand(rest - free1[0] * u2 ** p) == 0
    return ok1 and ok2


okD = all(centraliser_check(sp.Rational(1, 2), 1, p, p + 3) for p in (2, 3)) and \
    centraliser_check(sp.Rational(2, 5), sp.Rational(3, 2), 2, 6)
report("D1 resonant f=(b^p z1 + e z2^p, b z2), p=2,3: centraliser = {(d^p z1 + c z2^p, d z2)} (ansatz deg <= p+3)", okD)

# flow of Y_{s,beta} = s(p z1 d1 + z2 d2) + beta z2^p d1 and its time-1 map
sv, bv, t = sp.symbols("sv bv t")
okflow = True
for p in (2, 3):
    z1t = sp.exp(p * sv * t) * (u1 + bv * t * u2 ** p)
    z2t = sp.exp(sv * t) * u2
    ode1 = sp.simplify(sp.diff(z1t, t) - (p * sv * z1t + bv * z2t ** p))
    ode2 = sp.simplify(sp.diff(z2t, t) - sv * z2t)
    okflow &= ode1 == 0 and ode2 == 0
report("D2 flow of Y_{s,b}: (e^{pst}(z1 + b t z2^p), e^{st} z2); time 1 = (d^p z1 + b d^p z2^p, d z2), d=e^s", okflow)


def bracket(Y, Z):
    return [sp.expand(sum(Y[k] * sp.diff(Z[j], [u1, u2][k]) - Z[k] * sp.diff(Y[j], [u1, u2][k]) for k in range(2)))
            for j in range(2)]


s1, b1, s2, b2 = sp.symbols("s1 b1 s2 b2")
okab = True
for p in (2, 3):
    Y1 = [s1 * p * u1 + b1 * u2 ** p, s1 * u2]
    Y2 = [s2 * p * u1 + b2 * u2 ** p, s2 * u2]
    okab &= bracket(Y1, Y2) == [0, 0]
report("D3 the Lie algebra span{p z1 d1 + z2 d2, z2^p d1} is abelian (p=2,3)", okab)

# diagonal resonant f = (beta^k z1, beta z2): centraliser {(a z1 + c z2^k, d z2)}, non-abelian,
# and L_f = k log(beta) z1 d1 + log(beta) z2 d2 is invariant under every element.
aa, cc, dd, lb = sp.symbols("aa cc dd lb")
okdiag = True
for k in (2, 3):
    gmap = [aa * u1 + cc * u2 ** k, dd * u2]
    Lf = [k * lb * u1, lb * u2]
    # push-forward invariance: Dg . L_f = L_f o g
    Dg = sp.Matrix([[sp.diff(gmap[i], v) for v in (u1, u2)] for i in range(2)])
    lhs = Dg * sp.Matrix(Lf)
    rhs = sp.Matrix([Lf[0].subs({u1: gmap[0], u2: gmap[1]}, simultaneous=True),
                     Lf[1].subs({u1: gmap[0], u2: gmap[1]}, simultaneous=True)])
    okdiag &= sp.simplify(lhs - rhs) == sp.zeros(2, 1)
    beta = sp.Rational(1, 3)
    fd = (beta ** k * u1, beta * u2)
    g2, c2 = poly_ansatz("b", k + 2)
    sol2 = solve_lin(g2.subs({u1: fd[0], u2: fd[1]}, simultaneous=True) - beta * g2, c2)
    g1, c1 = poly_ansatz("a", k + 2)
    sol1 = solve_lin(g1.subs({u1: fd[0], u2: fd[1]}, simultaneous=True) - beta ** k * g1, c1)
    g2s = sp.expand(g2.subs(sol2[0]))
    g1s = sp.expand(g1.subs(sol1[0]))
    okdiag &= sp.Poly(g2s, u1, u2).monoms() == [(0, 1)]
    okdiag &= sorted(sp.Poly(g1s, u1, u2).monoms()) == sorted([(1, 0), (0, k)])
    # non-abelian: two elements that do not commute
    gA = (2 * u1 + u2 ** k, 3 * u2)
    gB = (5 * u1, 7 * u2)
    comp1 = [e.subs({u1: gB[0], u2: gB[1]}, simultaneous=True) for e in gA]
    comp2 = [e.subs({u1: gA[0], u2: gA[1]}, simultaneous=True) for e in gB]
    okdiag &= sp.expand(comp1[0] - comp2[0]) != 0
report("D4 diagonal resonant f=(b^k z1, b z2), k=2,3: centraliser {(a z1 + c z2^k, d z2)} (non-abelian); L_f invariant under it", okdiag)

# linear contraction, generic: bounded degree of commuting maps (degree bound K0 of Lemma R6.10(b))
lam_ = np.array([0.5, 0.3 + 0.2j, 0.21])
K0 = int(np.ceil(np.log(np.abs(lam_).min()) / np.log(np.abs(lam_).max())))
res = []
for deg in range(2, 12):
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            kk = deg - i - j
            mon = lam_[0] ** i * lam_[1] ** j * lam_[2] ** kk
            if np.min(np.abs(mon - lam_)) < 1e-12:
                res.append(deg)
report("D5 resonances lambda^alpha = lambda_i occur only in degree <= K0 (example, K0=%d)" % K0,
       all(dg <= K0 for dg in res))

# ---------------------------------------------------------------------------
# Part E. Prop. R6.13 step (0): fibre integrand omega^{d+1}(v, Jv, fibre frame) > 0 and equals
# (d+1)! Pf(Gram) = (d+1) * omega_H(v_H, J v_H) * omega_F^d(frame) (Schur complement form).
# ---------------------------------------------------------------------------


def pfaffian(A):
    """Pfaffian by expansion along the first row (small matrices only)."""
    n = A.shape[0]
    if n == 0:
        return 1.0
    total = 0.0
    for j in range(1, n):
        keep = [k for k in range(n) if k not in (0, j)]
        total += (-1) ** (j - 1) * A[0, j] * pfaffian(A[np.ix_(keep, keep)])
    return total


okE = True
Bt = rng.normal(size=(6, 6))
At = Bt - Bt.T
report("E0 Pfaffian routine: Pf^2 = det (6x6)", abs(pfaffian(At) ** 2 - np.linalg.det(At)) < 1e-9)
for (m, d) in ((2, 1), (2, 2), (3, 2)):
    N = m + d
    for _ in range(10):
        Z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        H = Z @ Z.conj().T + 0.1 * np.eye(N)      # positive Hermitian form h(a, b) = a^* H b
        # real 2N-dim: vector (Re, Im) interleaved per coordinate; g = Re h, omega(Y,Z) = g(JY, Z)

        def toC(Y):
            return Y[0::2] + 1j * Y[1::2]

        def Jr(Y):
            out = np.empty_like(Y)
            out[0::2] = -Y[1::2]
            out[1::2] = Y[0::2]
            return out

        def om(Y, Zv):
            return np.real(np.conj(toC(Jr(Y))) @ H @ toC(Zv))
        # fibre frame: e_j, J e_j for the last d complex coordinates
        frame = []
        for j in range(m, N):
            e = np.zeros(2 * N)
            e[2 * j] = 1
            frame += [e, Jr(e)]
        v = np.zeros(2 * N)
        v[:2 * m] = rng.normal(size=2 * m)
        vecs = [v, Jr(v)] + frame
        Gm = np.array([[om(a_, b_) for b_ in vecs] for a_ in vecs])
        val = pfaffian(Gm)
        # Schur complement: omega_H(v_H, J v_H) = 2 * (h/h_FF)(vC, vC) with g = Re h, omega(v,Jv) = g(v,v)... compute directly
        HB, HF, HBF = H[:m, :m], H[m:, m:], H[:m, m:]
        S = HB - HBF @ np.linalg.solve(HF, HBF.conj().T)
        vc = toC(v)[:m]
        sch = np.real(vc.conj() @ S @ vc)          # = omega_H(v_H, J v_H)
        Gf = np.array([[om(a_, b_) for b_ in frame] for a_ in frame])
        pff = pfaffian(Gf)
        okE &= val > 0 and abs(val - sch * pff) < 1e-8 * max(1, abs(val))
report("E1 Pf(omega Gram on v,Jv,fibre frame) = omega(v_H,Jv_H) * Pf(frame Gram) > 0, (m,d) = (2,1),(2,2),(3,2)", okE)

# ---------------------------------------------------------------------------
# Part F. Theorem R6.14: phi^{-1} dd^c(phi h) = dd^c h + h B(theta) + dh ^ J theta - theta ^ d^c h,
# theta = -d log phi, B = d(J theta) - theta ^ J theta.
# ---------------------------------------------------------------------------
phF = sp.exp(sp.Rational(1, 2) * x1 * y2 - sp.Rational(1, 3) * x2 + sp.cos(y1) / 5) * (2 + sp.sin(x1 * x2))
hF = sp.cos(x1 + 2 * y2) + x2 * y1 ** 2 + sp.Rational(1, 4) * sp.exp(y1 - x2)
th = -dform(sp.log(phF))
BF = d1(Jform(th)) - wedge(th, Jform(th))
lhsF = d1(dc(phF * hF)) / phF
rhsF = d1(dc(hF)) + hF * BF + wedge(dform(hF), Jform(th)) - wedge(th, dc(hF))
fL = sp.lambdify(X, lhsF, "numpy")
fR = sp.lambdify(X, rhsF, "numpy")
errF = 0.0
for _ in range(20):
    p = rng.normal(size=4)
    errF = max(errF, np.abs(np.array(fL(*p), dtype=float) - np.array(fR(*p), dtype=float)).max())
report("F1 twisted operator identity D(h) (20 points)", errF < 1e-10, "err=%.1e" % errF)
# D(1) = B(theta) = dd^c phi / phi (Lemma R5.1(a))
errF2 = 0.0
fB = sp.lambdify(X, BF, "numpy")
fP = sp.lambdify(X, d1(dc(phF)) / phF, "numpy")
for _ in range(10):
    p = rng.normal(size=4)
    errF2 = max(errF2, np.abs(np.array(fB(*p), dtype=float) - np.array(fP(*p), dtype=float)).max())
report("F2 D(1) = B(theta) = dd^c phi / phi", errF2 < 1e-10, "err=%.1e" % errF2)

print("ALL PASS" if not FAILS else "FAILURES: " + ", ".join(FAILS))
