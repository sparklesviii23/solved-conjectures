"""Complete gradient model (no derivative omitted), corrected chiral tensor.  Exact checks for Theorem 3, part 2."""
import itertools, random, sympy as sp
from sympy.polys.matrices import DomainMatrix
R = range(3); e = sp.LeviCivita; d = lambda i, j: int(i == j); random.seed(5); y = sp.symbols('y1:4')
lam, mu, b0 = sp.symbols('lambda mu b0'); a = sp.symbols('a1:6'); D = lambda f, *k: sp.diff(f, *[y[i] for i in k]) if k else f
print4 = lambda a_, A, b, B, C: 4*b0*(e(a_, b, C)*d(A, B)+e(A, b, C)*d(a_, B)+e(a_, B, C)*d(A, b)+e(A, B, C)*d(a_, b))
Bt = {k: (print4(*k)+print4(k[0], k[1], k[2], k[4], k[3]))/2 for k in itertools.product(R, repeat=5)}
def stress_from_energy(U):
    """P^{aA} = dW/dU_{a,A} - d_M H^{aAM},  H^{aAB} = dW/dU_{a,AB} symmetric in (A,B)."""
    G2 = {(i, j, k): D(U[i], j, k) for i in R for j in R for k in R}; lap = [sum(G2[i, j, j] for j in R) for i in R]; gd = [sum(G2[j, i, j] for j in R) for i in R]
    dv = sum(D(U[i], i) for i in R); H = {}
    for i, j, k in itertools.product(R, repeat=3):          # W2 = a1 lap.gd + a2 gd.gd + a3 lap.lap + a4 u_kij u_kij + a5 u_kij u_ikj
        h = lambda j, k: a[0]*(d(j, k)*gd[i]+lap[k]*d(i, j)) + 2*a[1]*gd[k]*d(i, j) + 2*a[2]*d(j, k)*lap[i] + 2*a[3]*G2[i, j, k] + 2*a[4]*G2[j, i, k]
        H[i, j, k] = (h(j, k)+h(k, j))/2 + sum(Bt[b, B, i, j, k]*D(U[b], B) for b in R for B in R)
    return sp.Matrix(3, 3, lambda i, A: lam*dv*d(i, A)+mu*(D(U[i], A)+D(U[A], i)) + sum(Bt[i, A, b, B, C]*D(U[b], B, C) for b in R for B in R for C in R) - sum(D(H[i, A, m], m) for m in R)).applyfunc(sp.expand)
curl = lambda V: [sum(e(i, j, k)*D(V[k], j) for j in R for k in R) for i in R]; div = lambda V: sum(D(V[i], i) for i in R); lapl = lambda f: sum(D(f, i, i) for i in R)
c1, c2, c3, c4 = a[0]/2+a[1], a[0]+a[1]+a[4], 2*(a[2]+a[3]), a[0]/2+a[4]
def formula(U):
    c, dv = curl(U), div(U); L = [lapl(u) for u in U]
    return sp.Matrix(3, 3, lambda i, A: lam*dv*d(i, A)+mu*(D(U[i], A)+D(U[A], i)) - b0*(8*D(c[i], A)+2*D(c[A], i)+4*sum(e(i, A, k)*D(dv, k) for k in R))
                     - c1*d(i, A)*lapl(dv) - c2*D(dv, i, A) - c3*D(L[i], A) - c4*D(L[A], i)).applyfunc(sp.expand)
poly = lambda n: sum(random.randint(-4, 4)*y[0]**i*y[1]**j*y[2]**k for i in range(n+1) for j in range(n+1) for k in range(n+1) if i+j+k <= n)
U = [poly(4) for _ in R]; ok = (stress_from_energy(U)-formula(U)).applyfunc(sp.expand) == sp.zeros(3); print('stress of the complete model = formula (6):', ok); assert ok
# skew part, as a matrix in (i, j) with U = e_j x Y
Y = [poly(5) for _ in R]; r = curl(Y); s = div(Y); LY = [lapl(q) for q in Y]; k = (c3-c4)
S = sp.zeros(3)
for j in R:
    P = formula([sum(e(i, j, l)*Y[l] for l in R) for i in R])
    for i in R: S[i, j] = sp.expand(sum(e(i, p, q)*P[p, q] for p in R for q in R))
T = sp.Matrix(3, 3, lambda i, j: 6*b0*(sum(e(i, l, j)*D(s, l) for l in R)-D(r[i], j)) + 8*b0*D(r[j], i) + k*(d(i, j)*lapl(s)-D(LY[i], j))).applyfunc(sp.expand)
ok = (S-T).applyfunc(sp.expand) == sp.zeros(3); print('axial vector of the skew part = formula (7):', ok); assert ok
tr = sp.expand(T.trace()-2*k*lapl(s)) == 0
Ci = sp.Matrix(3, 3, lambda m, j: sum(e(m, n, i)*D(T[i, j], n) for n in R for i in R)); trc = sp.expand(Ci.trace()+12*b0*lapl(s)) == 0
cr = curl(r); Cj = sp.Matrix(3, 3, lambda i, p: sum(e(p, q, j)*D(T[i, j], q) for q in R for j in R))
Cjf = sp.Matrix(3, 3, lambda i, p: 6*b0*(d(i, p)*lapl(s)-D(s, i, p)) + 8*b0*D(cr[p], i) + k*sum(e(p, q, i)*D(lapl(s), q) for q in R))
cj = (Cj-Cjf).applyfunc(sp.expand) == sp.zeros(3); print('trace, trace of curl in i, curl in j:', tr, trc, cj); assert tr and trc and cj
# polynomial solutions up to degree 5 for sample constants
def dimension(num, n=5):
    mons = [y[0]**i*y[1]**j*y[2]**l for i in range(n+1) for j in range(n+1) for l in range(n+1) if i+j+l <= n]; un = [(i, m) for i in R for m in mons]; cols = []
    for (i0, m) in un:
        col = {}
        for j in R:
            P = formula([e(i, j, i0)*m for i in R]).subs(num)
            for p in R:
                for q in R:
                    if P[p, q] != 0:
                        for mon, co in sp.Poly(P[p, q], *y).terms(): col[(j, p, q)+mon] = co
        cols.append(col)
    keys = sorted({q for c in cols for q in c}); M = sp.Matrix(len(keys), len(cols), lambda i, j: cols[j].get(keys[i], 0)); return len(un)-DomainMatrix.from_Matrix(M).to_field().rank()
F = sp.Rational; base = {lam: F(3, 2), mu: 2}
for name, v, bb in (('b0 != 0, c3 = c4', (4, 20, 0, 1, 0), F(1, 9)), ('b0 = 0, c3 != c4', (1, 3, 2, 1, F(1, 2)), 0)):
    n = dimension({**base, **dict(zip(a, v)), b0: bb}, 4); print(f'{name}: polynomial solutions of degree <= 4, dimension {n}'); assert n == 4
# exceptional centrosymmetric case b0 = 0, c3 = c4 = l^2 mu
l = sp.symbols('l', positive=True); w = sp.symbols('w1:4'); phi = sp.exp((y[0]+2*y[1]+2*y[2])/(3*l)); sub = dict(zip(a, [l**2*mu*q for q in (2, 10, 0, F(1, 2), 0)])); sub[b0] = 0
Y = [y[i]+D(phi, i) for i in R]; P = formula([sum(e(i, j, q)*w[j]*Y[q] for j in R for q in R) for i in R]).subs(sub)
ok = all(sp.simplify(q) == 0 for q in P); print('b0 = 0, c3 = c4 = l^2 mu: non-affine map with zero stress for every rotation:', ok); assert ok
idx = [(i, j, q) for i in R for j in R for q in R if j <= q]; g = sp.symbols('g0:18'); GG = {(i, j, q): g[idx.index((i, min(j, q), max(j, q)))] for i in R for j in R for q in R}
lp = [sum(GG[i, j, j] for j in R) for i in R]; gd = [sum(GG[j, i, j] for j in R) for i in R]
W = 2*sum(lp[i]*gd[i] for i in R)+10*sum(q*q for q in gd)+F(1, 2)*sum(GG[t]**2 for t in GG); import numpy as np
ev = np.linalg.eigvalsh(np.array(sp.hessian(sp.expand(W), g).tolist(), float)); print('its sixth-order energy is positive-definite, least eigenvalue:', round(float(ev[0]), 4)); assert ev[0] > 0
