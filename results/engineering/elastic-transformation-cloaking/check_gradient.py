"""Exact checks for the gradient-solid theorem (Conjecture 4.4 of arXiv:2101.00697).

M[i,j]  = (F_Xi^-1)^i_j,  D[i][j][k] = d_k M_ij (symmetric in j,k).  beta = 8 b0.
Dynamic constants of the physical body, up to the common factor J_Xi:
  A^{aAbB} = M_AP ( M_BQ At^{aPbQ} + D_BQC Bt^{aPbQC} )      (paper, eq. 4.15)
"""
import itertools, sympy as sp
lam, mu, be = sp.symbols('lambda mu beta')
a = [[sp.Symbol(f'a{i+1}{j+1}') for j in range(3)] for i in range(3)]
F = lambda i, j, k: sp.Symbol('F%d%d%d' % (i, *sorted((j, k))))
d = lambda i, j: int(i == j)
e = sp.LeviCivita
R = range(3)
At = lambda i, P, b, Q: lam*d(i, P)*d(b, Q) + mu*(d(i, b)*d(P, Q) + d(i, Q)*d(P, b))
Bt = lambda i, P, b, Q, C: be*(e(i, b, C)*d(P, Q) + e(P, b, C)*d(i, Q) + e(i, Q, C)*d(P, b) + e(P, Q, C)*d(i, b))
inner = {(i, P, b, B): sum(a[B][Q]*At(i, P, b, Q) for Q in R)
         + sum(F(B+1, Q+1, C+1)*Bt(i, P, b, Q, C) for Q in R for C in R)
         for i in R for P in R for b in R for B in R}
A = {(i, X, b, B): sp.expand(sum(a[X][P]*inner[i, P, b, B] for P in R)) for i in R for X in R for b in R for B in R}
double = lambda i, X, b, B: sp.expand(A[i, X, b, B] - A[X, i, b, B] - A[i, X, B, b] + A[X, i, B, b])
a11,a12,a13,a21,a22,a23,a31,a32,a33 = [x for r in a for x in r]
f = lambda s: F(int(s[0]), int(s[1]), int(s[2]))
# paper, eqs. (4.51)-(4.53)
p51 = (3*lam+2*mu)*(a12-a21)**2 + mu*(3*(a11-a22)**2+3*(a13**2+a23**2)+3*(a12+a21)**2+(a12-a21)**2) \
    + be*((a11-a22)*(f('123')+f('213')) + 2*(a12*f('223')-a21*f('113')) + a23*(f('111')-f('133')+f('212')) - a13*(f('112')+f('222')-f('233')))
p52 = (3*lam+2*mu)*(a23-a32)**2 + mu*(3*(a22-a33)**2+3*(a21**2+a31**2)+3*(a23+a32)**2+(a23-a32)**2) \
    + be*((a22-a33)*(f('213')+f('312')) + 2*(a23*f('313')-a32*f('212')) + a31*(-f('211')+f('222')+f('323')) - a21*(f('223')-f('311')+f('333')))
for name, idx, p in (('4.51', (0, 1, 0, 1), p51), ('4.52', (1, 2, 1, 2), p52)):
    q = double(*idx)
    q0, p0 = q.subs(be, 0), sp.expand(p).subs(be, 0)
    same = sp.expand(p0 - 3*q0) == 0; print(name, 'classical part = 3 x mine:', same); assert same
    qb, pb = sp.expand(q.coeff(be)), sp.expand(sp.expand(p).coeff(be))
    r = sp.Rational(0)
    for c in (1, -1, 2, -2, 3, -3, sp.Rational(3, 2), -sp.Rational(3, 2), sp.Rational(1, 2), -sp.Rational(1, 2), 6, -6):
        if sp.expand(pb - c*qb) == 0: r = c
    print(name, 'chiral part ratio paper/mine:', r); 
    assert r != 0
# 27 equations: A^{aA[bB]}=0  <=>  lam div U I + 2 mu sym grad U - 2 beta sym grad curl U = 0 for U = omega x Y
y = sp.symbols('y1:4'); w = sp.symbols('w1:4')
Y = [sp.Function(f'Y{i}')(*y) for i in R]
U = [sum(e(i, j, k)*w[j]*Y[k] for j in R for k in R) for i in R]
curl = [sum(e(i, j, k)*sp.diff(U[k], y[j]) for j in R for k in R) for i in R]
div = sum(sp.diff(U[i], y[i]) for i in R)
ok = True
for i in R:
    for P in R:
        lhs = sum(At(i, P, b, Q)*sp.diff(U[b], y[Q]) for b in R for Q in R) + sum(Bt(i, P, b, Q, C)*sp.diff(U[b], y[Q], y[C]) for b in R for Q in R for C in R)
        rhs = lam*div*d(i, P) + mu*(sp.diff(U[i], y[P])+sp.diff(U[P], y[i])) - be*(sp.diff(curl[i], y[P])+sp.diff(curl[P], y[i]))
        ok &= sp.expand((lhs-rhs).doit()) == 0
print('stress of image of rotation = lam div U I + 2 sym grad(mu U - beta curl U):', ok); assert ok
