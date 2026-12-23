"""Computer algebra for the steps of the proof: vector-field identities (Lemmas 4, 5), multipoles (Lemma 5), constant of Lemma 2, area constant of Theorem 1(c)."""
import sympy as sp
from scipy.special import jn_zeros
def rep(ok, t): print('PASS' if ok else 'FAIL', t)
x, y, s, a, k, K, z, c, v = sp.symbols('x y s a k K z c v', real=True); X = (x, y)
def ident(V, m, f):
    """div[(2V.grad f + m f) grad f - |grad f|^2 V] minus grad f . A grad f, for harmonic f"""
    g = [sp.diff(f, q) for q in X]; h = 2*sum(p*q for p, q in zip(V, g))+m*f; n2 = sum(q*q for q in g); div = sum(sp.diff(h*g[i]-n2*V[i], X[i]) for i in range(2)); A = sp.Matrix(2, 2, lambda i, j: sp.diff(V[j], X[i])+sp.diff(V[i], X[j])+(m-sum(sp.diff(V[l], X[l]) for l in range(2)) if i == j else 0)); G = sp.Matrix(g); return sp.simplify(div-(G.T*A*G)[0]), A
f = sp.exp(k*y)*sp.cos(k*x)+c*(x**3-3*x*y**2)+v*(x**2-y**2); r2 = x**2+y**2
V = (x*(x**2-y**2)/r2, 2*x**2*y/r2); e, A = ident(V, 1, f); rep(e == 0 and sp.simplify(A.trace()) == 2 and sp.simplify(A.det()) == 0, 'Lemma 5: identity, trace 2, determinant 0')
rep(sp.simplify((V[0]*x+V[1]*(y+s))-x**2*(r2+2*s*y)/r2) == 0 and [sp.simplify(q.subs(y, 0)) for q in V] == [x, 0], 'Lemma 5: sign on the circle, V = (x, 0) on the surface')
V = (x, sp.Integer(0)); e, A = ident(V, 1, f); rep(e == 0 and sp.simplify(A-sp.Matrix([[2, 0], [0, 0]])) == sp.zeros(2), 'Lemma 4: the volume term is 2 |grad_x f|^2')
g = sp.exp(-k*(z+s))+(k+K)/(k-K)*sp.exp(-k*s)*sp.exp(k*z); rep(sp.simplify((sp.diff(g, z)-K*g).subs(z, 0)) == 0, 'Lemma 5: multipoles satisfy the surface condition')
H = sp.symbols('H', positive=True); q = sp.tanh(H)*sp.integrate(sp.expand(sp.sinh(v).rewrite(sp.exp)**2), (v, 0, H))/sp.sinh(H)**2; rep(max(abs(float((q-(1-2*H/sp.sinh(2*H))/2).subs(H, t).evalf(30))) for t in (sp.Rational(1, 10), 1, 5)) < 1e-15, 'Lemma 2: constant (1 - 2 k0h/sinh 2k0h)/2')
rep(abs(jn_zeros(0, 1)[0]**2/(4*sp.pi.evalf())-.460211) < 1e-6, 'Theorem 1(c): area constant 0.4602')
