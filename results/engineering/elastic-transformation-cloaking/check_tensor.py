"""Chiral constants of arXiv:2101.00697: printed tensor (4.25), its index symmetry, and the corrected form. Exact."""
import itertools, random, sympy as sp
R = range(3); e = sp.LeviCivita; d = lambda i, j: int(i == j); lam, mu, b0 = sp.symbols('lambda mu b0'); y = sp.symbols('y1:4'); random.seed(3)
printed = lambda a, A, b, B, C: 4*b0*(e(a, b, C)*d(A, B)+e(A, b, C)*d(a, B)+e(a, B, C)*d(A, b)+e(A, B, C)*d(a, b))
fixed = lambda a, A, b, B, C: (printed(a, A, b, B, C)+printed(a, A, b, C, B))/2
bad = lambda t: sum(sp.expand(t(a, A, b, B, C)-t(a, A, b, C, B)) != 0 for a, A, b, B, C in itertools.product(R, repeat=5))
minor = lambda t: all(sp.expand(t(a, A, b, B, C)-t(A, a, b, B, C)) == 0 for a, A, b, B, C in itertools.product(R, repeat=5))
print('components that break B^{aAbBC} = B^{aAbCB}: printed', bad(printed), ', corrected', bad(fixed)); assert bad(printed) and not bad(fixed)
assert minor(printed) and minor(fixed); print('symmetry in the first pair (balance of angular momentum): both forms')
mons = [y[0]**i*y[1]**j*y[2]**k for i in range(4) for j in range(4) for k in range(4) if i+j+k <= 3]
U = [sum(random.randint(-5, 5)*m for m in mons) for _ in R]
c = [sum(e(i, j, k)*sp.diff(U[k], y[j]) for j in R for k in R) for i in R]; dv = sum(sp.diff(U[i], y[i]) for i in R)
def stress(t):
    P = sp.zeros(3)
    for a in R:
        for A in R:
            P[a, A] = lam*dv*d(a, A)+mu*(sp.diff(U[a], y[A])+sp.diff(U[A], y[a])) + sum((t(a, A, b, B, C)-t(b, B, a, A, C))*sp.diff(U[b], y[B], y[C]) for b in R for B in R for C in R)
    return P.applyfunc(sp.expand)
for name, t, k in (('printed', printed, 8), ('corrected', fixed, 5)):
    P = stress(t); target = sp.Matrix(3, 3, lambda a, A: lam*dv*d(a, A)+mu*(sp.diff(U[a], y[A])+sp.diff(U[A], y[a]))-k*b0*(sp.diff(c[a], y[A])+sp.diff(c[A], y[a])))
    ok = ((P+P.T)/2-target).applyfunc(sp.expand) == sp.zeros(3); print(f'{name}: symmetric part of the stress = lam div U I + 2 sym grad(mu U - {k} b0 curl U): {ok}; stress symmetric: {(P-P.T).applyfunc(sp.expand) == sp.zeros(3)}'); assert ok
# number of independent equations in A^{aA[bB]} = 0 as linear conditions on (M, grad M)
Ms = [[sp.Symbol(f'm{i}{j}') for j in R] for i in R]; G = lambda i, j, k: sp.Symbol('g%d%d%d' % (i, *sorted((j, k)))); un = [x for r in Ms for x in r]+sorted({G(i, j, k) for i in R for j in R for k in R}, key=str)
At = lambda i, P, b, Q: lam*d(i, P)*d(b, Q)+mu*(d(i, b)*d(P, Q)+d(i, Q)*d(P, b)); num = {lam: sp.Rational(3, 2), mu: 2, b0: sp.Rational(1, 7)}
for name, t in (('printed', printed), ('corrected', fixed)):
    T = lambda i, P, b, B: sum(Ms[B][Q]*At(i, P, b, Q) for Q in R)+sum(G(B, Q, C)*(t(i, P, b, Q, C)-t(b, Q, i, P, C)) for Q in R for C in R)
    E = [sp.expand((T(i, P, b, B)-T(i, P, B, b)).subs(num)) for i in R for P in R for b, B in ((0, 1), (0, 2), (1, 2))]
    print(f'{name}: 27 equations, {sp.Matrix([[q.coeff(u) for u in un] for q in E]).rank()} independent')
