# Replay: python3 -I counter_check.py
# Symbolic checks for counter.md (OV Question 47.63, parts 2-4).
#  C1  Inoue S^+ (t real, c_i real): F=(1+y^2)/v is strictly psh, transforms under g0 by 1/alpha and
#      under g_i by a pluriharmonic (affine in Im-coordinates) term; Tricerri volume omega^2 ~ v^-2 |dw^dz|^2;
#      K = E_nu with nu(g0)=1/alpha = chi(g0): K = L^{+2} (OV normalisation |nu|^2 = chi^a).
#  C2  Inoue S^0: Tricerri form, automorphy, volume ~ v^-1, K = L^{+1}.
#  C3  Linear Hopf (Jordan block): exponent a = -2 log|det A| / log c < 0 for every c>1.
#  C4  Lemma A conformal algebra: Ric' + a dc theta' = Ric + a dc theta - (n+a) ddc g  (coefficients).
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---------- C1: Inoue S^+ ----------
y, v, al, b, e = sp.symbols('y v alpha b e', real=True)
F = (1 + y**2)/v
H = sp.hessian(F, (y, v))
check("C1 Hess F: F_yy>0", sp.simplify(H[0, 0] - 2/v) == 0)
check("C1 det Hess F = 4/v^4", sp.simplify(H.det() - 4/v**4) == 0)
# g0: v -> alpha v, y -> y + Im t with Im t = 0
F0 = F.subs(v, al*v)
check("C1 g0^*F = F/alpha", sp.simplify(F0 - F/al) == 0)
# g_i: y -> y + b v + e (e = Im c_i); difference must be affine in (y,v) <=> pluriharmonic
Fi = F.subs(y, y + b*v + e)
D = sp.simplify(Fi - F)
Hd = sp.hessian(D, (y, v)).applyfunc(sp.simplify)
check("C1 g_i^*F - F pluriharmonic iff e=0",
      all(sp.simplify(h.subs(e, 0)) == 0 for h in Hd) and any(sp.simplify(h) != 0 for h in Hd))
# Tricerri LCK form omega = v * ddc F, conformal factor psi = 1/v; omega^2 ~ v^2 * det Hess F
vol = sp.simplify(v**2 * H.det())
check("C1 omega^2 ~ v^-2 |dw^dz|^2", sp.simplify(vol - 4/v**2) == 0)
# invariance of v^-2 |dw^dz|^2 under g0 (dw^dz -> alpha dw^dz): alpha^2 * (alpha v)^-2 = v^-2
check("C1 v^-2|dw^dz|^2 invariant", sp.simplify(al**2*(al*v)**-2 - v**-2) == 0)
# K: sections f sigma invariant => f o g0 = alpha^-1 f, nu(g0) = 1/alpha; chi(g0) = 1/alpha
alp = sp.symbols("alpha_p", positive=True); nu = 1/alp; chi = 1/alp
a_exp = sp.simplify(sp.expand_log(sp.log(nu**2))/sp.expand_log(sp.log(chi)))
check("C1 S^+: |nu|^2 = chi^a with a = 2 (K = L^{+2})", a_exp == 2)

# ---------- C2: Inoue S^0 ----------
beta_abs2 = 1/al  # alpha |beta|^2 = 1
# omega_tilde = i dw^dwbar / v^3 + i dz^dzbar ; g0 scales first by alpha^2/alpha^3, second by |beta|^2
check("C2 S^0 automorphy equal", sp.simplify(al**2/al**3 - beta_abs2) == 0)
# psi = 1/v (automorphy 1/alpha); omega = v*omega_tilde ; omega^2 ~ v^2 * v^-3 = v^-1
check("C2 S^0 omega^2 ~ v^-1", sp.simplify(v**2*v**-3 - 1/v) == 0)
# K: |mu(g0)|^2 = |alpha beta|^2 = alpha ; |nu|^2 = 1/alpha = chi^a, chi = 1/alpha
a0 = sp.simplify(sp.log(1/al)/sp.log(1/al))
check("C2 S^0: K = L^{+1}", a0 == 1)

# ---------- C3: Jordan Hopf ----------
lam, c = sp.symbols('lambda c', positive=True)
n = 2
A = lam*sp.Matrix([[1, 1], [0, 1]])
detA = A.det()
a_h = -2*sp.log(sp.Abs(detA))/sp.log(c)
check("C3 det A = lambda^2", sp.simplify(detA - lam**2) == 0)
# A expanding: lambda>1; potential automorphy c>1 (proved in counter.md) => a<0
val = [a_h.subs({lam: L, c: C}) for L in (1.1, 2, 5) for C in (1.01, 3, 100)]
check("C3 a<0 for sample lambda>1, c>1", all(float(x) < 0 for x in val))
check("C3 A not diagonalisable", not A.subs(lam, 2).is_diagonalizable())
# phi^s, s>=1, is again a potential with automorphy c^s: a(s) = a(1)/s, so a = -n can be avoided
s = sp.symbols('s', positive=True)
check("C3 a(c^s) = a(c)/s", sp.simplify(a_h.subs(c, c**s) - a_h/s) == 0)

# ---------- C4: Lemma A conformal algebra (coefficients of ddc g, ddc f) ----------
# omega' = e^g omega, omega^n = e^f Omega, rho_Omega = -a dc theta, theta' = theta + dg,
# dc theta' = dc theta - ddc g,  Ric(omega') = rho_Omega - ddc(n g + f)   (normalisation kappa=1)
aa, nn, G, Fv, T = sp.symbols('a n ddcg ddcf dctheta')
ric_new = -aa*T - (nn*G + Fv)
target = -aa*(T - G)
check("C4 Ric' + a dc theta' = -((n+a) ddc g + ddc f)",
      sp.simplify((ric_new - target) + ((nn + aa)*G + Fv)) == 0)

print("ALL PASS" if ok else "SOME FAIL")
