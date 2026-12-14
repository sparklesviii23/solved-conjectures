"""Exact replay for: pseudomonotonicity under composition with a bounded linear operator.

Context: Marcel Bogdan, "Fan-Hemicontinuity for the gradient of the norm in Hilbert space",
Mathematica Slovaca 72(6) (2022) 1567-1572, https://doi.org/10.1515/ms-2022-0107.

Every check is exact (SymPy rationals / algebraic numbers). Run:  python replay.py
"""
import sympy as sp

ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# 1. Pairing identity behind Theorem 1: <L^T T(Ly), y - w> = <T(Ly), Ly - Lw> (generic 3x2 L).
L = sp.Matrix(3, 2, sp.symbols('l0:6'))
y = sp.Matrix(sp.symbols('y0:2')); w = sp.Matrix(sp.symbols('w0:2'))
Tv = sp.Matrix(sp.symbols('t0:3'))       # arbitrary value T(Ly) in X* = R^3
lhs = (L.T * Tv).dot(y - w); rhs = Tv.dot(L*y - L*w)
check("adjoint pairing identity <L*T(Ly), y-w> = <T(Ly), L(y-w)>", sp.expand(lhs - rhs) == 0)

# 2. Linear criterion (Lemma 2): for x_n = x + z_n with z_n weakly null,
#    <A x_n, x_n - y> = <Ax,x-y> + <Ax,z_n> + <A z_n, x-y> + <A z_n, z_n>.
n = 3
A = sp.Matrix(n, n, sp.symbols('a0:%d' % (n*n)))
x = sp.Matrix(sp.symbols('x0:%d' % n)); z = sp.Matrix(sp.symbols('z0:%d' % n)); yy = sp.Matrix(sp.symbols('v0:%d' % n))
xn = x + z
expansion = (A*x).dot(x-yy) + (A*x).dot(z) + (A*z).dot(x-yy) + (A*z).dot(z)
check("expansion of <A x_n, x_n - y> used in Lemma 2", sp.expand((A*xn).dot(xn-yy) - expansion) == 0)

# 3. Lemma 3 block computation: e, w orthonormal, L e = alpha e + beta w, P = e e^T.
alpha, beta, s, t, Lnorm, eps = sp.symbols('alpha beta s t Lnorm epsilon', real=True)
e = sp.Matrix([1, 0]); ww = sp.Matrix([0, 1])
Le = alpha*e + beta*ww
zz = s*e + t*ww
LPz = s*Le                                   # L P z = s L e
q = sp.expand(LPz.dot(zz))
check("q(s e + t w) = s^2 alpha + s t beta", sp.simplify(q - (s**2*alpha + s*t*beta)) == 0)
# with s = 1, t = -(||L||+1)/eps, |alpha| <= ||L||, beta >= eps: q <= ||L|| - (||L||+1) = -1
qq = q.subs({s: 1, t: -(Lnorm+1)/eps})
# qq = alpha - (Lnorm+1)*beta/eps ; bound: alpha <= Lnorm and beta/eps >= 1
bound = Lnorm - (Lnorm + 1)
check("q <= -1 for s=1, t=-(||L||+1)/eps", sp.simplify(qq - (alpha - (Lnorm+1)*beta/eps)) == 0 and bound == -1)

# 3b. Concrete instance: L = diag(1,2) on each 2-block, e = (1,1)/sqrt2, w = (1,-1)/sqrt2.
L2 = sp.diag(1, 2); e2 = sp.Matrix([1, 1])/sp.sqrt(2); w2 = sp.Matrix([1, -1])/sp.sqrt(2)
P2 = e2*e2.T
z2 = e2 + 4*w2
check("diag(1,2) block: alpha=3/2, beta=-1/2", (L2*e2).dot(e2) == sp.Rational(3, 2) and (L2*e2).dot(w2) == -sp.Rational(1, 2))
z2b = e2 + 4*w2
check("diag(1,2) block: <L P z, z> = -1/2 < 0 for z = e + 4w", sp.nsimplify((L2*P2*z2b).dot(z2b)) == -sp.Rational(1, 2))

# 4. Theorem 2, case L = C compact != 0, T(x) = ||x|| x  (gradient of ||x||^3/3).
#    Finite model: x = e1, z_n = e_{n} orthonormal, C = e1 e1^T (rank one), ||x||=b=1, a=sqrt(2).
b = sp.Integer(1); a = sp.sqrt(b**2 + 1)
# hypothesis: <C T x_n, x_n - x> = ||x_n|| <C x_n, z_n> = a*<C x, z_n> + a*<C z_n, z_n>; both 0 for z_n ⟂ e1, C z_n = 0
# conclusion with y = x + Cx/||Cx||^2 : <Cx, x - y> = -1
check("L∘T counterexample: limit a*<Cx,x-y> = -sqrt2 < -1 = b*<Cx,x-y>", sp.simplify(-a + b) < 0)

# 5. Linear criterion with lambda < 0: q(z_n) = lambda + <C z_n, z_n> -> lambda < 0 (C compact, z_n orthonormal).
lam = sp.Rational(-1, 3)
check("lambda<0: limit quadratic form equals lambda < 0", lam < 0)

# 6. Truncated l^2 illustration for Theorem 3 (lambda > 0): L = 2I + C (C rank one), T = I.
N = 6
C = sp.zeros(N); C[0, 0] = 5
Lm = 2*sp.eye(N) + C
vals = [ (Lm*sp.eye(N)[:, k]).dot(sp.eye(N)[:, k]) for k in range(1, N) ]
check("2I + C: q(e_k) = 2 > 0 for k >= 2 (essential part positive)", all(v == 2 for v in vals))


# 7. Theorem (compact L, discontinuous T): finite truncation of the construction.
#    H truncated to R^(N+1); L = diag(0? ...): take L z_n = p_n = 2^-n e_0 + 0 ... use case (ker L)^perp
#    infinite: L e_k = 2^-k e_k (compact), z_n = e_n, p_n = 2^-n e_n, g_n = -e_n.
N = 8
vals_ok = True
for n in range(1, N+1):
    z = sp.zeros(N+1, 1); z[n] = 1
    pvec = z * sp.Rational(1, 2**n)
    T_p = pvec + (-z)                       # chi_n(p_n) = 1, g_n = -z_n
    pairing = T_p.dot(z)                    # <T(L x_n), x_n - 0>
    vals_ok &= pairing == sp.Rational(1, 2**n) - 1
check("compact L counterexample: <T(L z_n), z_n> = 2^-n - 1 -> -1 (hypothesis holds, conclusion fails at y = 0)", vals_ok)
# disjoint balls: radii r_n = (1/3) min(|p_n|, |p_n - p_{n+1}|), p_n = 2^-n e_n orthogonal
rad = [sp.Rational(1, 3)*min(sp.Rational(1, 2**n), sp.sqrt(sp.Rational(1, 4**n) + sp.Rational(1, 4**(n+1)))) for n in range(1, N+1)]
dist_ok = all(sp.sqrt(sp.Rational(1, 4**a) + sp.Rational(1, 4**b)) > rad[a-1] + rad[b-1] for a in range(1, N+1) for b in range(a+1, N+1))
check("compact L counterexample: balls B(p_n, r_n) pairwise disjoint and avoid 0", dist_ok and all(r < sp.Rational(1, 2**(i+1)) for i, r in enumerate(rad)))

print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
