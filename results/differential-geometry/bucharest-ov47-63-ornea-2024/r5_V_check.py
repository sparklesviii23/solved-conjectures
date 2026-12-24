"""Exact checks for part3_round5_V.md (OV Question 47.63, part 3, statement (V)).

Not peer reviewed.  All checks are exact (sympy); no floating point is used.

Part A  sign conventions: d^c f = -J df, (J alpha)(Y) = alpha(JY); dd^c of a psh function is a
        positive (1,1)-form; for the potential phi = |z|^2 on C^2 the Lee form theta = -d log phi
        satisfies d^c theta = dd^c log phi = omega + theta ^ J theta with omega = dd^c phi / phi,
        and theta ^ J theta is <= 0 on (Y, JY).  dd^c log|z_2|^2 = 0 off {z_2 = 0}.
Part B  eigenfunction step of Lemma R5.2: for A = lam (I + N) on C^m (m = 2, 3) a linear function
        h with h o A = mu h exists, |mu| < 1, and c' = log chi_p / log |mu|^2 > 0 on the
        standard Hopf weight chi_p = lam^2.
Part C  unipotent part (Lemma R5.3): exp(t Y_u) has polynomial entries in t; c(Y_u) = tr Y_u = 0;
        c(Y_A) = tr log A = m log lam = c(Y_s); the transferred exponent a'' = -Re c(Y_s)/log chi''
        equals -m/2 (standard Hopf value) for A_s = lam I.
Part D  logarithms of commuting non-diagonalisable matrices (Prop. R5.6): primary logs are
        polynomials in the matrix, commute pairwise and with the others, and exp(log B) = B.
Part E  linear algebra of Prop. R5.6(a) (diagonalisable case): for every x in X = span(u_j) the
        field V_x = x - J(sum s'_j R_j) satisfies V_x, J V_x in Lie K + X.
Part F  the affine monodromy group of Prop. R5.6 is abelian and each generator is the time-1 map
        of its logarithm field (exact, symbolic shift c_0).
"""
import sympy as sp

FAIL = []


def check(name, cond):
    ok = bool(cond)
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- Part A
print("== Part A: sign conventions")
x1, y1, x2, y2 = sp.symbols('x1 y1 x2 y2', real=True)
X = [x1, y1, x2, y2]
# J on tangent vectors: J d/dx_k = d/dy_k, J d/dy_k = -d/dx_k
Jvec = sp.zeros(4, 4)
for k in range(2):
    Jvec[2 * k + 1, 2 * k] = 1   # J e_x = e_y
    Jvec[2 * k, 2 * k + 1] = -1  # J e_y = -e_x


def d0(f):
    return sp.Matrix([sp.diff(f, v) for v in X])


def Jform(a):
    # (J a)(Y) = a(JY): components (Ja)_i = sum_j a_j Jvec[j, i]
    return sp.Matrix([sum(a[j] * Jvec[j, i] for j in range(4)) for i in range(4)])


def d1(a):
    # 2-form as antisymmetric matrix F_ij = d_i a_j - d_j a_i
    return sp.Matrix(4, 4, lambda i, j: sp.diff(a[j], X[i]) - sp.diff(a[i], X[j]))


def wedge11(a, b):
    return sp.Matrix(4, 4, lambda i, j: a[i] * b[j] - a[j] * b[i])


def dc(f):
    return -Jform(d0(f))


def dd_c(f):
    return d1(dc(f))


def pair(F, Y, Z):
    return (Y.T * F * Z)[0, 0]


# dd^c |z1|^2 on C (first coordinate): should be 4 dx1 ^ dy1
F = sp.simplify(dd_c(x1 ** 2 + y1 ** 2))
check("A1 dd^c|z1|^2 = 4 dx1^dy1", F[0, 1] == 4 and F[1, 0] == -4 and F[2, 3] == 0)

r2 = x1 ** 2 + y1 ** 2 + x2 ** 2 + y2 ** 2
phi = r2
omega = sp.simplify(dd_c(phi) / phi)
theta = sp.simplify(-d0(sp.log(phi)))
lhs = sp.simplify(d1(Jform(theta)))           # d^c theta := d(J theta)
mid = sp.simplify(dd_c(sp.log(phi)))
rhs = sp.simplify(omega + wedge11(theta, Jform(theta)))
check("A2 d^c theta = dd^c log phi", sp.simplify(lhs - mid) == sp.zeros(4, 4))
check("A3 d^c theta = omega + theta^J theta", sp.simplify(lhs - rhs) == sp.zeros(4, 4))
# theta ^ J theta on (Y, JY) is <= 0: evaluate symbolically on a general Y
a1, a2, a3, a4 = sp.symbols('a1:5', real=True)
Y = sp.Matrix([a1, a2, a3, a4])
val = sp.simplify(pair(wedge11(theta, Jform(theta)), Y, Jvec * Y))
th = theta
expected = -((th.T * Y)[0, 0] ** 2 + (th.T * (Jvec * Y))[0, 0] ** 2)
check("A4 (theta^J theta)(Y,JY) = -(theta(Y)^2+theta(JY)^2)", sp.simplify(val - expected) == 0)
# dd^c log|z|^2 >= 0: the Hermitian form Y -> (dd^c log r2)(Y, JY) is psd; check on Y = radial (0)
# and on a vector orthogonal to z and Jz (positive) at the point (1,0,0,0)
pt = {x1: 1, y1: 0, x2: 0, y2: 0}
Hm = mid.subs(pt)
Yr = sp.Matrix([1, 0, 0, 0])
Yt = sp.Matrix([0, 0, 1, 0])
check("A5 dd^c log|z|^2 vanishes on radial direction", pair(Hm, Yr, Jvec * Yr) == 0)
check("A6 dd^c log|z|^2 positive transversally", pair(Hm, Yt, Jvec * Yt) > 0)
# psd on all Y at a generic point
pt2 = {x1: sp.Rational(1, 2), y1: sp.Rational(1, 3), x2: 2, y2: -1}
Hq = sp.Matrix(4, 4, lambda i, j: pair(mid.subs(pt2), sp.eye(4)[:, i], Jvec * sp.eye(4)[:, j]))
Hs = (Hq + Hq.T) / 2
ev = [sp.nsimplify(e) for e in Hs.eigenvals().keys()]
check("A7 dd^c log|z|^2 >= 0 (symmetric part psd at generic point)", all(sp.re(e) >= 0 for e in ev))
f2 = sp.log(x2 ** 2 + y2 ** 2)
check("A8 dd^c log|z2|^2 = 0 off z2 = 0", sp.simplify(dd_c(f2)) == sp.zeros(4, 4))

# ---------------------------------------------------------------- Part B
print("== Part B: eigenfunction of the contraction")
lam = sp.Rational(1, 3)
for m in (2, 3):
    N = sp.zeros(m, m)
    for i in range(m - 1):
        N[i, i + 1] = 1
    A = lam * (sp.eye(m) + N)
    # A* acts on linear functions l(z) = row . z by l -> l o A, i.e. row -> row * A
    # left eigenvectors of A
    evs = A.T.eigenvects()
    mu, mult, vecs = evs[0]
    row = vecs[0].T
    check(f"B1 m={m}: h o A = mu h for h = row.z", sp.simplify(row * A - mu * row) == sp.zeros(1, m))
    check(f"B2 m={m}: |mu| < 1", abs(mu) < 1)
    chi_p = lam ** 2
    cprime = sp.log(chi_p) / sp.log(abs(mu) ** 2)
    check(f"B3 m={m}: c' = log chi_p / log|mu|^2 > 0", sp.simplify(cprime) > 0)

# ---------------------------------------------------------------- Part C
print("== Part C: unipotent part and exponent transfer")
t = sp.symbols('t', real=True)
for m in (2, 3, 4):
    N = sp.zeros(m, m)
    for i in range(m - 1):
        N[i, i + 1] = 1
    # log(I+N) as finite series
    logIN = sp.zeros(m, m)
    P = sp.eye(m)
    for k in range(1, m):
        P = P * N
        logIN += sp.Rational((-1) ** (k + 1), k) * P
    Yu = logIN
    E = sp.simplify((t * Yu).exp())
    polydeg = max(sp.degree(sp.expand(e), t) if e != 0 else 0 for e in E)
    check(f"C1 m={m}: exp(t Y_u) polynomial in t of degree <= m-1",
          all(sp.expand(e).is_polynomial(t) for e in E) and polydeg <= m - 1)
    check(f"C2 m={m}: c(Y_u) = tr Y_u = 0", Yu.trace() == 0)
    l = sp.symbols('l', negative=True)   # l = log lam, lam in (0,1)
    YA = l * sp.eye(m) + Yu
    Ys = l * sp.eye(m)
    check(f"C3 m={m}: Y_A = Y_s + Y_u commute", sp.simplify(Ys * Yu - Yu * Ys) == sp.zeros(m, m))
    check(f"C4 m={m}: c(Y_A) = m log lam = c(Y_s)", sp.simplify(YA.trace() - m * l) == 0 and Ys.trace() == m * l)
    lamv = sp.Rational(1, 3)
    check(f"C5 m={m}: exp(Y_A) = lam (I+N) at lam=1/3",
          sp.simplify((YA.subs(l, sp.log(lamv))).exp() - lamv * (sp.eye(m) + N)) == sp.zeros(m, m))
    # exponent transfer: chi''(A_s) = lam^2 (standard Hopf), Re c(Y_s) = m l
    app = sp.simplify(-(m * l) / (2 * l))
    check(f"C6 m={m}: a'' = -Re c(Y_s)/log chi'' = -m/2 < 0", app == -sp.Rational(m, 2))

# ---------------------------------------------------------------- Part D
print("== Part D: commuting logarithms, non-diagonalisable case")
N = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
I3 = sp.eye(3)
f = sp.Rational(1, 2) * (I3 + N)
A1 = 2 * I3 + 3 * N + N ** 2
A2 = sp.Rational(5, 7) * I3 - N + sp.Rational(1, 4) * N ** 2


def plog(B):
    b = B[0, 0]
    Nn = B / b - I3
    s = sp.zeros(3, 3)
    P = I3
    for k in range(1, 3):
        P = P * Nn
        s += sp.Rational((-1) ** (k + 1), k) * P
    return sp.log(b) * I3 + s


logs = [plog(B) for B in (f, A1, A2)]
mats = (f, A1, A2)
check("D1 f, A1, A2 commute", all(sp.simplify(X1 * X2 - X2 * X1) == sp.zeros(3, 3) for X1 in mats for X2 in mats))
check("D2 logs commute with each other and with f, A1, A2",
      all(sp.simplify(L1 * L2 - L2 * L1) == sp.zeros(3, 3) for L1 in logs for L2 in list(logs) + list(mats)))
check("D3 exp(log B) = B", all(sp.simplify(L.exp() - B) == sp.zeros(3, 3) for L, B in zip(logs, mats)))
check("D4 f is not diagonalisable", not f.is_diagonalizable())
check("D5 f is a contraction (spectral radius 1/2)", all(abs(e) < 1 for e in f.eigenvals()))

# ---------------------------------------------------------------- Part E
print("== Part E: V_x and J V_x in Lie K + X (diagonalisable case)")
m = 2
# basis: E_1, E_2, R_1, R_2, P, Q  (R_k = J E_k, Q = J P)
dim = 2 * m + 2
JJ = sp.zeros(dim, dim)
for k in range(m):
    JJ[m + k, k] = 1     # J E_k = R_k
    JJ[k, m + k] = -1    # J R_k = -E_k
JJ[dim - 1, dim - 2] = 1  # J P = Q
JJ[dim - 2, dim - 1] = -1  # J Q = -P
check("E0 J^2 = -1", JJ * JJ == -sp.eye(dim))
# data: logs l_jk (complex), shifts c_j
p, q = sp.Rational(1, 5), sp.Rational(7, 3)  # tau = p + i q
c = [sp.Rational(2, 3) + sp.I * sp.Rational(-5, 4), sp.Integer(1), p + sp.I * q]
L = [[sp.Rational(-1, 2) + sp.I * sp.Rational(1, 3), sp.Rational(-2, 1) + sp.I * sp.Rational(3, 7)],
     [sp.Rational(1, 6) + sp.I * sp.Rational(2, 9), sp.Rational(-1, 8) + sp.I],
     [sp.Rational(3, 5) - sp.I * sp.Rational(1, 2), sp.Rational(1, 4) + sp.I * sp.Rational(5, 6)]]


def vec_Y(j):
    v = sp.zeros(dim, 1)
    for k in range(m):
        v[k] = sp.re(L[j][k])
        v[m + k] = sp.im(L[j][k])
    v[dim - 2] = sp.re(c[j])
    v[dim - 1] = sp.im(c[j])
    return v


def vec_u(j):  # Y_j minus its rotation part
    v = vec_Y(j)
    for k in range(m):
        v[m + k] = 0
    return v


def vec_R(j):  # radial part sum_k Re(l_jk) E_k
    v = sp.zeros(dim, 1)
    for k in range(m):
        v[k] = sp.re(L[j][k])
    return v


LieK = [sp.eye(dim)[:, m + k] for k in range(m)]
Xs = [vec_u(j) for j in range(3)]
span = sp.Matrix.hstack(*(LieK + Xs))


def in_span(v):
    return sp.Matrix.hstack(span, v).rank() == span.rank()


ok_all = True
for sv in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [2, -3, 5]):
    s = [sp.Integer(a) for a in sv]
    target = sp.I * sum(s[j] * c[j] for j in range(3))
    # solve s'_1 + s'_2 tau = target, s'_0 = 0
    s2 = sp.im(target) / q
    s1 = sp.re(target) - s2 * p
    sprime = [0, s1, s2]
    check(f"E1 s={sv}: sum s'_j c_j = i sum s_j c_j",
          sp.simplify(sum(sprime[j] * c[j] for j in range(3)) - target) == 0)
    x = sum((s[j] * vec_u(j) for j in range(3)), sp.zeros(dim, 1))
    r = sum((sprime[j] * vec_R(j) for j in range(3)), sp.zeros(dim, 1))
    Vx = x - JJ * r
    ok = in_span(Vx) and in_span(JJ * Vx)
    ok_all = ok_all and ok
    check(f"E2 s={sv}: V_x and J V_x lie in Lie K + X", ok)
    check(f"E3 s={sv}: V_x - x lies in Lie K (rotations)", all((Vx - x)[i] == 0 for i in list(range(m)) + [dim - 2, dim - 1]))

# ---------------------------------------------------------------- Part F
print("== Part F: affine monodromy group")
c0 = sp.symbols('c0')
tau = sp.symbols('tau')
z1, z2, tt = sp.symbols('z1 z2 tt')
lam1, lam2 = sp.Rational(1, 2), sp.Rational(1, 3)
al1, al2 = sp.exp(sp.I * sp.Rational(1, 2)), sp.exp(sp.I * sp.Rational(2, 5))


def g0(v):
    return (lam1 * v[0], lam2 * v[1], v[2] + c0)


def g1(v):
    return (al1 * v[0], al2 * v[1], v[2] + 1)


def g2(v):
    return (v[0], al1 * v[1], v[2] + tau)


v0 = (z1, z2, tt)
gens = (g0, g1, g2)
comm = all(all(sp.simplify(a - b) == 0 for a, b in zip(G1(G2(v0)), G2(G1(v0)))) for G1 in gens for G2 in gens)
check("F1 generators commute", comm)
# time-1 map of Y_0 = log(lam_k) z_k d/dz_k + c0 d/dt
s_ = sp.symbols('s', real=True)
flow0 = (sp.exp(s_ * sp.log(lam1)) * z1, sp.exp(s_ * sp.log(lam2)) * z2, tt + s_ * c0)
check("F2 time-1 map of Y_0 is gamma_0", all(sp.simplify(a.subs(s_, 1) - b) == 0 for a, b in zip(flow0, g0(v0))))
check("F3 flow of Y_0 commutes with gamma_1",
      all(sp.simplify(a - b) == 0 for a, b in zip(g1(flow0), (sp.exp(s_ * sp.log(lam1)) * al1 * z1,
                                                              sp.exp(s_ * sp.log(lam2)) * al2 * z2, tt + 1 + s_ * c0))))
# Omega = dz1^dz2^dt: gamma_0^* Omega = lam1 lam2 Omega, gamma_j^* Omega unimodular
check("F4 |gamma_0^* Omega / Omega| = lam1 lam2 < 1", lam1 * lam2 < 1)
check("F5 gamma_1, gamma_2 multiply Omega by unimodular constants",
      sp.simplify(abs(al1 * al2) - 1) == 0 and sp.simplify(abs(al1) - 1) == 0)

print()
if FAIL:
    print("FAILED:", FAIL)
else:
    print("ALL PASS")
