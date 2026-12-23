# Coordinate checks that the Lie-algebra models used in lck_solvmanifolds.py are the right ones.
#  (A) Inoue S^0 = OT type (1,1):  G0 = {(w,z) -> (e^s w + a, e^{(1/2 - i lam) s}... )} acting on H x C
#  (B) Inoue S^+ : G_kappa = {(s,a,b,c)}:  w -> e^s w + a,  z -> z + b w + c + i kappa s  (a,b,c real)
#      contains every S^+ lattice  g0:(w,z)->(alpha w, z+t),  g_i:(w,z)->(w+a_i, z+b_i w+c_i)  (a_i,b_i,c_i real),
#      with kappa = Im t / log alpha;  G_kappa acts simply transitively and holomorphically.
# We verify: the coframe is invariant under the group action, its structure equations, and that the
# holomorphic coordinate differentials dw, dz lie in the span of the declared (1,0)-forms.
import sympy as sp

x, y, u, v = sp.symbols('x y u v', real=True)
X = [x, y, u, v]
s, a, b, c, lam, kap = sp.symbols('s a b c lambda kappa', real=True)

def d0(f):            # function -> 1-form (list of 4 coefficients)
    return [sp.diff(f, q) for q in X]

def d1(w):            # 1-form -> 2-form as dict {(i,j): coeff}, i<j
    out = {}
    for i in range(4):
        for j in range(i + 1, 4):
            out[(i, j)] = sp.simplify(sp.diff(w[j], X[i]) - sp.diff(w[i], X[j]))
    return out

def wedge11(p, q):
    return {(i, j): sp.simplify(p[i] * q[j] - p[j] * q[i]) for i in range(4) for j in range(i + 1, 4)}

def pullback1(w, F):  # F = images of coordinates; pull back 1-form w by map F
    Jm = sp.Matrix([[sp.diff(Fi, q) for q in X] for Fi in F])
    wF = sp.Matrix([[sp.sympify(wi).subs(dict(zip(X, F)), simultaneous=True) for wi in w]])
    return [sp.simplify(t) for t in (wF * Jm)]

def same(p, q):
    return all(sp.simplify(pi - qi) == 0 for pi, qi in zip(p, q))

def lin2(coeffs):     # combination of 2-forms
    out = {}
    for k, f in coeffs:
        for key, val in f.items():
            out[key] = sp.simplify(out.get(key, 0) + k * val)
    return out

def eq2(p, q):
    return all(sp.simplify(p.get(k, 0) - q.get(k, 0)) == 0 for k in set(p) | set(q))

ok = True
# ---------------- (B) S^+
m = (v - kap * sp.log(y)) / y
e1 = [0, 1 / y, 0, 0]
e2 = [1 / y, 0, 0, 0]
e3 = [y * t for t in d0(m)]
e4 = [-m, 0, 1, 0]
F = [sp.exp(s) * x + a, sp.exp(s) * y, u + b * x + c, v + b * y + kap * s]
for name, w in [('e1', e1), ('e2', e2), ('e3', e3), ('e4', e4)]:
    r = same(pullback1(w, F), w)
    print('S^+ invariance of', name, ':', r); ok &= r
r = eq2(d1(e1), {}) and eq2(d1(e2), lin2([(-1, wedge11(e1, e2))])) and \
    eq2(d1(e3), wedge11(e1, e3)) and eq2(d1(e4), wedge11(e2, e3))
print('S^+ structure equations de1=0, de2=-e12, de3=e13, de4=e23:', r); ok &= r
# dw = y(e2 + i e1);  dz = e4 + i(e3 + kappa e1) + m y (e2 + i e1)
dw = [1, sp.I, 0, 0]; dz = [0, 0, 1, sp.I]
phi1 = [p + sp.I * q for p, q in zip(e2, e1)]
phi2 = [p + sp.I * (q + kap * r_) for p, q, r_ in zip(e4, e3, e1)]
r = same(dw, [y * t for t in phi1]) and same(dz, [p + m * y * q for p, q in zip(phi2, phi1)])
print('S^+ dw, dz in span of (1,0)-forms e2+i e1, e4+i(e3+kappa e1):', r); ok &= r
# lattice elements lie in G_kappa:  g0 = (s=log alpha, a=0, b=0, c=Re t) with Im t = kappa log alpha
al, tr, ti = sp.symbols('alpha t_r t_i', positive=True)
g0 = [w_.subs({s: sp.log(al), a: 0, b: 0, c: tr, kap: ti / sp.log(al)}) for w_ in F]
print('S^+ g0 in G_kappa: z -> z + t  :', sp.simplify(g0[2] - (u + tr)) == 0 and sp.simplify(g0[3] - (v + ti)) == 0)
# composition closes (group): compose two elements and compare with the formula
s2, a2, b2, c2 = sp.symbols('s2 a2 b2 c2', real=True)
F2 = [sp.exp(s2) * x + a2, sp.exp(s2) * y, u + b2 * x + c2, v + b2 * y + kap * s2]
comp = [f.subs(dict(zip(X, F2)), simultaneous=True) for f in F]
target = [sp.exp(s + s2) * x + sp.exp(s) * a2 + a, sp.exp(s + s2) * y,
          u + (b2 + b * sp.exp(s2)) * x + c2 + c + b * a2, v + (b2 + b * sp.exp(s2)) * y + kap * (s + s2)]
r = all(sp.simplify(p - q) == 0 for p, q in zip(comp, target))
print('S^+ G_kappa closed under composition:', r); ok &= r

# ---------------- (A) S^0 :  w -> e^s w + a,  z -> beta(s) z + (p + i q), beta(s)=e^{(-1/2 + i lam) s}
# real form: write z = u + i v; zeta = y^{1/2} e^{-i lam log y} dz
th = lam * sp.log(y)
zr = [0, 0, sp.sqrt(y) * sp.cos(th), sp.sqrt(y) * sp.sin(th)]   # Re zeta
zi = [0, 0, -sp.sqrt(y) * sp.sin(th), sp.sqrt(y) * sp.cos(th)]  # Im zeta
p_, q_ = sp.symbols('p q', real=True)
B = sp.exp(-s / 2)
Fu = B * (sp.cos(lam * s) * u - sp.sin(lam * s) * v) + p_
Fv = B * (sp.sin(lam * s) * u + sp.cos(lam * s) * v) + q_
F0 = [sp.exp(s) * x + a, sp.exp(s) * y, Fu, Fv]
for name, w in [('e1', e1), ('e2', e2), ('e3=Re zeta', zr), ('e4=Im zeta', zi)]:
    r = same(pullback1(w, F0), w)
    print('S^0 invariance of', name, ':', r); ok &= r
de3 = lin2([(sp.Rational(1, 2), wedge11(e1, zr)), (lam, wedge11(e1, zi))])
de4 = lin2([(sp.Rational(1, 2), wedge11(e1, zi)), (-lam, wedge11(e1, zr))])
r = eq2(d1(zr), de3) and eq2(d1(zi), de4)
print('S^0 structure equations de3 = 1/2 e13 + lam e14, de4 = 1/2 e14 - lam e13:', r); ok &= r
print('ALL GROUP CHECKS PASS:', ok)
