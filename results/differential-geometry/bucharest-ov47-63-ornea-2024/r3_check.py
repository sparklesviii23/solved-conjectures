# Checks for part3_round3.md (OV Question 47.63, part 3, round 3). Not peer reviewed.
# Run: python3 -I r3_check.py
# One core, a few seconds. Output: r3_check.log.
#
# (A) Kato data of non-blow-up type in dimension 3: the smooth toric modification of C^3 at 0
#     obtained by blowing up 0 and then a torus-invariant line in the exceptional P^2.
#     Checks: every chart is unimodular, the cones subdivide the positive orthant, both
#     exceptional divisors lie over 0, and the Jacobian of pi vanishes on each exceptional
#     divisor to order 2 and 3 (positive discrepancy), i.e. pi^*(dz1^dz2^dz3) vanishes exactly
#     on the exceptional divisor. This illustrates Theorem R3.6; it is not an input of the proof
#     (there E is defined as the zero set of pi^*dz).
# (B) A compact quotient Gamma\G with left-invariant J (G = universal cover of E(2) times R) that
#     carries a closed holomorphic 1-form with zero invariant part (Remark R3.4): the
#     mechanism of Theorem R3.2 is not empty at the level of holomorphic forms.
# (C) Prop. R3.8 on the standard Hopf manifold: Re c_V = w k for the Euler field.
# (D) Added after the round 4 check: the non-diagonal Hopf manifold
#     H_A = (C^n minus 0)/<A>, A = lam (I + N), is the counterexample to the old Theorem R3.9 (1) => (2)
#     (Theorem R3.9(iii)). Exact checks for n = 2, 3: D = log A is a finite series, exp(D) = A,
#     [D, A] = 0, c_V = tr D = n log lam (V = Dz has a periodic flow on H_A); the flow exp(isD) of JV
#     has an entry lam^{is} * i s (polynomial growth) and |det exp(isD)| = 1, which is the argument of
#     Theorem R3.9(iii) that the JV-flow is not relatively compact.
# (E) Lemma R3.9a(b) in real coordinates with the conventions omega(Y,Z) = g(JY,Z), (J a)(Y) = a(JY),
#     d^c f = -J df: on C^2 minus {z1 z2 = 0}, omega = dd^c psi for a non-radial potential psi that is
#     homogeneous of weight -kappa for the real flow of U = D'z (D' = diag(d1, d2), d_j < 0) and
#     invariant under JU. Checks |U|^2_g = kappa^2 psi exactly, i.e. dd^c(kappa^{-2}|U|^2_g) = omega,
#     and that U psi = -kappa psi, (JU) psi = 0, omega > 0 at a sample point. An illustration of the
#     constants of Lemma R3.9a(b), not an input of its proof.
import itertools
import sympy as sp

ok_all = True
def report(name, ok, extra=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"{name}: {'PASS' if ok else 'FAIL'} {extra}")

# ---------------------------------------------------------------- (A)
e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
v = (1, 1, 1)          # blow-up of the origin, exceptional divisor E1
u = (1, 1, 2)          # blow-up of the line E1 cap {z3-axis side} = orbit of cone {v, e3}
cones = [(u, e2, e3), (v, e2, u), (e1, u, e3), (e1, v, u), (e1, e2, v)]
x = sp.symbols('x1:4', positive=True)
total_area = sp.Integer(0)
for c in cones:
    A = sp.Matrix(c).T                    # columns = rays
    det = A.det()
    report(f"A1 unimodular {c}", abs(det) == 1, f"det={det}")
    # chart map z_j = prod_i x_i^{A[j,i]}
    z = [sp.prod([x[i]**A[j, i] for i in range(3)]) for j in range(3)]
    Jac = sp.Matrix(3, 3, lambda j, i: sp.diff(z[j], x[i])).det()
    Jac = sp.factor(sp.simplify(Jac))
    expo = [sum(c[i]) - 1 for i in range(3)]
    predicted = det * sp.prod([x[i]**expo[i] for i in range(3)])
    report(f"A2 Jacobian {c}", sp.simplify(Jac - predicted) == 0, f"Jac={Jac}")
    for i, r in enumerate(c):
        if r in (v, u):
            # divisor {x_i = 0}: all z_j vanish there iff every coordinate of r is positive
            report(f"A3 ray {r} lies over 0 and Jacobian order {expo[i]} > 0",
                   all(t > 0 for t in r) and expo[i] > 0)
    # area of the cross-section triangle (rays normalised to x+y+z = 1), relative units
    P = [sp.Matrix(r) / sum(r) for r in c]
    area = abs(sp.Matrix.hstack(*P).det())
    total_area += area
report("A4 cones subdivide the orthant (normalised areas sum to 1)", sp.simplify(total_area - 1) == 0,
       f"sum={sp.nsimplify(total_area)}")
print("   discrepancies: a(E1) = |v|_1 - 1 = 2, a(E2) = |u|_1 - 1 = 3")

# ---------------------------------------------------------------- (B)
t, X, Y, s = sp.symbols('t x y s', real=True)
coords = (t, X, Y, s)
# left-invariant frame of G = R_t x| C_{x+iy} times R_s, (t,z,s)(t',z',s') = (t+t', z+e^{it}z', s+s')
F = {
    'Et': (1, 0, 0, 0),
    'Ex': (0, sp.cos(t), sp.sin(t), 0),
    'Ey': (0, -sp.sin(t), sp.cos(t), 0),
    'Es': (0, 0, 0, 1),
}
def vf_bracket(V, W):
    return tuple(sp.simplify(sum(V[k] * sp.diff(W[i], coords[k]) - W[k] * sp.diff(V[i], coords[k])
                                 for k in range(4))) for i in range(4))
report("B1 [Et,Ex] = Ey", vf_bracket(F['Et'], F['Ex']) == tuple(sp.simplify(c) for c in F['Ey']))
report("B2 [Et,Ey] = -Ex", vf_bracket(F['Et'], F['Ey']) == tuple(sp.simplify(-c) for c in F['Ex']))
# J: Et -> Es, Ex -> Ey (left-invariant). In coordinates J d/dt = d/ds, J d/dz = i d/dz.
names = ['Et', 'Ex', 'Ey', 'Es']
Jmap = {'Et': ('Es', 1), 'Es': ('Et', -1), 'Ex': ('Ey', 1), 'Ey': ('Ex', -1)}
def apply_J(V):
    # express V in the frame, then apply J
    M = sp.Matrix([list(F[n]) for n in names]).T
    cvec = M.solve(sp.Matrix(V))
    out = sp.zeros(4, 1)
    for k, n in enumerate(names):
        tgt, sgn = Jmap[n]
        out += sgn * cvec[k] * sp.Matrix(F[tgt])
    return tuple(sp.simplify(c) for c in out)
# Nijenhuis tensor on frame pairs
def N(V, W):
    JV, JW = apply_J(V), apply_J(W)
    a = vf_bracket(JV, JW); b = apply_J(vf_bracket(JV, W)); c = apply_J(vf_bracket(V, JW))
    d = vf_bracket(V, W)
    return tuple(sp.simplify(a[i] - b[i] - c[i] - d[i]) for i in range(4))
nij_ok = all(all(cc == 0 for cc in N(F[p], F[q])) for p, q in itertools.combinations(names, 2))
report("B3 J integrable (Nijenhuis = 0 on the frame)", nij_ok)
# sigma = dz = dx + i dy (a 1-form; coefficients on coordinate vectors)
sigma = (0, 1, sp.I, 0)
def ev(form, V):
    return sp.simplify(sum(form[i] * V[i] for i in range(4)))
typ_ok = all(sp.simplify(sp.expand_complex((ev(sigma, apply_J(F[n])) - sp.I * ev(sigma, F[n])).rewrite(sp.cos))) == 0
             for n in names)
report("B4 sigma = dz is of type (1,0) for J", typ_ok)
# d sigma in coordinates: (d sigma)_{ij} = d_i sigma_j - d_j sigma_i
dsig_coord = [sp.simplify(sp.diff(sigma[j], coords[i]) - sp.diff(sigma[i], coords[j]))
              for i, j in itertools.combinations(range(4), 2)]
# d sigma on frame pairs: d sigma(V, W) = V(sigma(W)) - W(sigma(V)) - sigma([V, W])
def dvf(V, f):
    return sum(V[k] * sp.diff(f, coords[k]) for k in range(4))
dsig_frame = [sp.simplify(sp.expand_complex((dvf(F[p], ev(sigma, F[q])) - dvf(F[q], ev(sigma, F[p]))
                                             - ev(sigma, vf_bracket(F[p], F[q]))).rewrite(sp.cos)))
              for p, q in itertools.combinations(names, 2)]
report("B5 sigma closed (d sigma = 0 in coordinates and on all frame pairs)",
       all(c == 0 for c in dsig_coord) and all(c == 0 for c in dsig_frame),
       f"coordinate components={dsig_coord}, frame components={dsig_frame}")
# coefficients of sigma in the invariant coframe and their averages over Gamma\G
coef = {n: ev(sigma, F[n]) for n in names}
avg = {n: sp.simplify(sp.integrate(coef[n], (t, 0, 2 * sp.pi)) / (2 * sp.pi)) for n in names}
report("B6 sigma not invariant, average zero", any(sp.diff(coef[n], t) != 0 for n in names)
       and all(avg[n] == 0 for n in names), f"coefficients={coef}, averages={avg}")
print("   Gamma = <(2pi,0,0), (0,1,0), (0,i,0), (0,0,1)> acts by translations in (t, z, s): Gamma\\G = T^4.")

# ---------------------------------------------------------------- (C)
n = 3
zs = sp.symbols('z1:4')
# Euler field V^{1,0} = sum z_j d/dz_j, Omega = dz1^...^dzn: L_V Omega = div(V) Omega, div = n
c_V = sum(sp.diff(zj, zj) for zj in zs)
k = 2                      # flow e^t z scales phi = |z|^2 by e^{2t}
w = sp.Rational(n, 2)      # Hopf: a = -n/2 (proof.md normalisation), w = -a
report("C1 Hopf, Euler field: Re c_V = w k", sp.simplify(c_V - w * k) == 0, f"c_V={c_V}, w*k={w*k}")

# ---------------------------------------------------------------- (D)
lam = sp.symbols('lam', positive=True)
s_ = sp.symbols('s', real=True)
for n in (2, 3):
    I = sp.eye(n)
    N = sp.Matrix(n, n, lambda i, j: 1 if j == i + 1 else 0)
    A = lam * (I + N)
    Lg = sum(((-1)**(k + 1) * N**k / k for k in range(1, n)), sp.zeros(n, n))   # log(I + N), finite
    expL = sum((Lg**k / sp.factorial(k) for k in range(0, n)), sp.zeros(n, n))  # Lg nilpotent
    D = sp.log(lam) * I + Lg
    expD = sp.exp(sp.log(lam)) * expL          # log(lam) I commutes with Lg
    report(f"D1 n={n}: exp(log(I+N)) = I+N and exp(D) = A (V = Dz has period 1 on H_A)",
           sp.simplify(expL - (I + N)) == sp.zeros(n, n) and sp.simplify(expD - A) == sp.zeros(n, n))
    report(f"D2 n={n}: [D, A] = 0", sp.simplify(D * A - A * D) == sp.zeros(n, n))
    cV = sp.simplify(D.trace())
    report(f"D3 n={n}: c_V = tr D = n log lam (nonzero for 0 < lam < 1)", sp.simplify(cV - n * sp.log(lam)) == 0,
           f"c_V={cV}")
    # flow of JV: exp(i s D) = lam^{i s} exp(i s Lg)
    expisL = sum(((sp.I * s_ * Lg)**k / sp.factorial(k) for k in range(0, n)), sp.zeros(n, n))
    E = sp.exp(sp.I * s_ * sp.log(lam)) * expisL
    entry = sp.simplify(E[0, 1] / sp.exp(sp.I * s_ * sp.log(lam)))
    detE = sp.simplify(E.det())
    report(f"D4 n={n}: exp(isD)[0,1] = lam^(is) * i s (grows), |det exp(isD)| = 1",
           sp.simplify(entry - sp.I * s_) == 0
           and sp.simplify(sp.Abs(detE) - 1) == 0, f"entry/lam^(is)={entry}, det={detE}")

# ---------------------------------------------------------------- (E)
x1, y1, x2, y2 = sp.symbols('x1 y1 x2 y2', positive=True)
R = (x1, y1, x2, y2)
d1, d2 = sp.Integer(-1), sp.Rational(-3, 2)
kappa = sp.Integer(3)
q1, q2 = kappa / (2 * abs(d1)), kappa / (2 * abs(d2))        # 3/2 and 1
bb = sp.Rational(1, 5)
r1, r2 = x1**2 + y1**2, x2**2 + y2**2
psi = r1**q1 + r2**q2 + bb * r1**(q1 / 2) * r2**(q2 / 2)
Jm = sp.Matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])  # J d/dx = d/dy, J d/dy = -d/dx
dpsi = sp.Matrix([sp.diff(psi, c) for c in R])
dcpsi = -(Jm.T * dpsi)                     # (J a)(Y) = a(JY): components (J a)_b = sum_c a_c J_cb
Om = sp.Matrix(4, 4, lambda a_, b_: sp.diff(dcpsi[b_], R[a_]) - sp.diff(dcpsi[a_], R[b_]))
G = Om * Jm                                # g(Y, Z) = omega(Y, JZ)
U = sp.Matrix([d1 * x1, d1 * y1, d2 * x2, d2 * y2])
JU = Jm * U
normU = sp.simplify((U.T * G * U)[0, 0])
Upsi = sp.simplify((U.T * dpsi)[0, 0] + kappa * psi)
JUpsi = sp.simplify((JU.T * dpsi)[0, 0])
pt = {x1: sp.Rational(3, 10), y1: sp.Rational(7, 10), x2: sp.Rational(11, 10), y2: sp.Rational(2, 5)}
Gs = sp.Matrix(G.subs(pt)).evalf(30)
sym_err = max(abs(v) for v in (Gs - Gs.T))
import numpy as np
eigs = list(np.linalg.eigvalsh(np.array(((Gs + Gs.T) / 2).tolist(), dtype=float)))
report("E1 U psi = -kappa psi and (JU) psi = 0 (homogeneity of the potential)", Upsi == 0 and JUpsi == 0)
report("E2 |U|^2_g = kappa^2 psi exactly, so dd^c(kappa^-2 |U|^2_g) = omega (Lemma R3.9a(b))",
       sp.simplify(normU - kappa**2 * psi) == 0, f"|U|^2 - kappa^2 psi = {sp.simplify(normU - kappa**2 * psi)}")
report("E3 g symmetric and positive definite at a sample point", sym_err < 1e-25 and min(eigs) > 0,
       "eigenvalues " + ", ".join("%.4f" % e for e in sorted(eigs)))

print("ALL PASS" if ok_all else "SOME FAIL")
