"""Exact replay: coalgebraic interpretation of the spectral-dependent Yang-Baxter equation (13).

Source: L. B. Iantovics, F. F. Nichita, "On the Colored and the Set-Theoretical Yang-Baxter
Equations", Axioms 10(3) (2021) 146, Sections 4 and 6, doi:10.3390/axioms10030146.
Run:  python replay.py     (needs sympy)
"""
import itertools
import sympy as sp

ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

al = sp.Symbol('alpha')
cz, cw, sz, sw = sp.symbols('c_z c_w s_z s_w')
# addition law = coproduct of C_alpha:  Delta(c) = c(x)c + alpha s(x)s,  Delta(s) = c(x)s + s(x)c
czw = cz*cw + al*sz*sw
szw = sz*cw + cz*sw
Y1, Y2 = sp.symbols('Y1 Y2', commutative=False)

def reduce_sq(expr):
    """Rewrite Y_i*Y_i -> alpha repeatedly in a noncommutative polynomial."""
    expr = sp.expand(expr)
    for _ in range(6):
        new = sp.expand(expr.subs({Y1**2: al, Y2**2: al}))
        if new == expr: break
        expr = new
    return expr

def coeffs(expr):
    out = {}
    for t in sp.Add.make_args(sp.expand(expr)):
        c, nc = t.args_cnc()
        k = sp.Mul(*nc); out[k] = sp.expand(out.get(k, 0) + sp.Mul(*c))
    return {k: v for k, v in out.items() if v != 0}

E = lambda c, s, Y: c + s*Y
LHS = E(cz, sz, Y1)*E(czw, szw, Y2)*E(cw, sw, Y1)
RHS = E(cw, sw, Y2)*E(czw, szw, Y1)*E(cz, sz, Y2)
Omega = Y1*Y2*Y1 - Y2*Y1*Y2 + al*(Y1 - Y2)
diff = reduce_sq(LHS - RHS) - sp.expand(sz*sw*szw*Omega)
check("Main identity: LHS(13) - RHS(13) = s(z) s(w) s(z+w) * Omega in the free algebra mod Y_i^2 = alpha",
      coeffs(diff) == {})

# counit / group-like checks of the dual algebra C_alpha^* = k[Y]/(Y^2 - alpha)
# basis dual to (c, s): eps = c^*, Y = s^*. Convolution f*g = (f (x) g) o Delta.
def conv(f, g):  # f, g: dicts on {'c','s'}
    D = {'c': [('c', 'c', 1), ('s', 's', al)], 's': [('c', 's', 1), ('s', 'c', 1)]}
    return {x: sp.expand(sum(k*f[a]*g[b] for a, b, k in D[x])) for x in 'cs'}
eps = {'c': 1, 's': 0}; Yd = {'c': 0, 's': 1}
check("dual algebra: eps is the unit", conv(eps, Yd) == Yd and conv(Yd, eps) == Yd)
check("dual algebra: Y*Y = alpha*eps", conv(Yd, Yd) == {'c': al, 's': 0})
z, w = sp.symbols('z w'); b = sp.Symbol('beta', positive=True)
evz = {'c': sp.cosh(b*z), 's': sp.sinh(b*z)/b}; evw = {'c': sp.cosh(b*w), 's': sp.sinh(b*w)/b}
p = conv(evz, evw)
check("ev_z * ev_w = ev_{z+w} for (cosh(bz), sinh(bz)/b), alpha = b^2",
      all(sp.simplify((p[x] - {'c': sp.cosh(b*(z+w)), 's': sp.sinh(b*(z+w))/b}[x]).subs(al, b**2).rewrite(sp.exp)) == 0 for x in 'cs'))

# Idempotent form (alpha = beta^2 != 0): P_i = (1 + Y_i/beta)/2; Omega = 8 beta^3 (P1P2P1 - P2P1P2)
P1s, P2s = sp.symbols('P1 P2', commutative=False)
sub = {Y1: b*(2*P1s - 1), Y2: b*(2*P2s - 1)}
def reduce_idem(expr):
    expr = sp.expand(expr)
    for _ in range(6):
        new = sp.expand(expr.subs({P1s**2: P1s, P2s**2: P2s}))
        if new == expr: break
        expr = new
    return expr
Om_P = reduce_idem(Omega.subs(sub).subs(al, b**2))
check("Omega = 8 beta^3 (P1 P2 P1 - P2 P1 P2) with P_i = (1 + Y_i/beta)/2",
      coeffs(sp.expand(Om_P - 8*b**3*(P1s*P2s*P1s - P2s*P1s*P2s))) == {})

# Universal algebras have dimension 6: faithful regular representations on k[S_3].
perms = list(itertools.permutations(range(3)))
idx = {p: i for i, p in enumerate(perms)}
def compose(p, q): return tuple(p[q[i]] for i in range(3))
def length(p): return sum(1 for i in range(3) for j in range(i+1, 3) if p[i] > p[j])
s1, s2 = (1, 0, 2), (0, 2, 1)
def op(si, kind):
    M = sp.zeros(6)
    for p in perms:
        q = compose(p, si)
        if length(q) > length(p): M[idx[q], idx[p]] = 1
        else: M[idx[p], idx[p]] = 1 if kind == 'hecke0' else 0
    return M
for kind, name in [('hecke0', '0-Hecke H_3(0)'), ('nil', 'nil-Coxeter NC_3')]:
    A, B = op(s1, kind), op(s2, kind)
    rel_sq = (A*A == A and B*B == B) if kind == 'hecke0' else (A*A == sp.zeros(6) and B*B == sp.zeros(6))
    words = [sp.eye(6), A, B, A*B, B*A, A*B*A]
    rank = sp.Matrix([list(Wm) for Wm in words]).rank()
    check(f"{name}: generators satisfy the defining relations", rel_sq and A*B*A == B*A*B)
    check(f"{name}: words 1,g1,g2,g1g2,g2g1,g1g2g1 independent (dimension 6)", rank == 6)

# Explicit 2-dimensional V example beyond hypothesis (12): J = beta(2P - I), P = p (x) p'
p_ = sp.Matrix([[1, 0], [0, 0]]); pp = sp.Matrix([[0, 0], [1, 1]])
P = sp.kronecker_product(p_, pp); I2 = sp.eye(2); I4 = sp.eye(4)
J = b*(2*P - I4)
J12 = sp.kronecker_product(J, I2); J23 = sp.kronecker_product(I2, J)
check("example: J^2 = beta^2 I", sp.simplify(J*J - b**2*I4) == sp.zeros(4))
check("example: hypothesis (12) FAILS (J12 J23 != J23 J12)", sp.simplify(J12*J23 - J23*J12) != sp.zeros(8))
check("example: Omega(J12, J23) = 0", sp.simplify(J12*J23*J12 - J23*J12*J23 + b**2*(J12 - J23)) == sp.zeros(8))
Rz = lambda t, M: sp.cosh(b*t)*sp.eye(8) + sp.sinh(b*t)/b*M
L13 = Rz(z, J12)*Rz(z+w, J23)*Rz(w, J12); R13 = Rz(w, J23)*Rz(z+w, J12)*Rz(z, J23)
check("example: R(z) = exp(zJ) satisfies (13) for all z, w", sp.simplify((L13 - R13).applyfunc(lambda e: e.rewrite(sp.exp))) == sp.zeros(8))
# a J violating Omega gives a failure of (13)
J2 = b*(2*sp.kronecker_product(sp.Matrix([[1, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 1]])) - I4)
K12 = sp.kronecker_product(J2, I2); K23 = sp.kronecker_product(I2, J2)
Om2 = sp.simplify(K12*K23*K12 - K23*K12*K23 + b**2*(K12 - K23))
val = (Rz(1, K12)*Rz(2, K23)*Rz(1, K12) - Rz(1, K23)*Rz(2, K12)*Rz(1, K23)).subs(b, 1)
check("control: Omega != 0 implies (13) fails at z = w = 1, beta = 1", Om2 != sp.zeros(8) and sp.N(val.norm(), 30) > 1e-6)

print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
