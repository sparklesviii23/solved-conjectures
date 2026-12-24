# Lie-algebra checks for ANALYSIS-2 (Problem 7.1). Run: python -I checks.py
import sympy as sp
from itertools import combinations

def bracket_matrix_check(dim, br):
    """br: dict (i,j)->{k:coef} for i<j, basis 0..dim-1. Check Jacobi."""
    def b(u, v):
        out = [0]*dim
        for i in range(dim):
            for j in range(dim):
                if u[i] == 0 or v[j] == 0 or i == j: continue
                key, sgn = ((i, j), 1) if i < j else ((j, i), -1)
                for k, c in br.get(key, {}).items():
                    out[k] += sgn*u[i]*v[j]*c
        return [sp.expand(x) for x in out]
    E = [[1 if r == c else 0 for c in range(dim)] for r in range(dim)]
    for a, bb, c in combinations(range(dim), 3):
        x, y, z = E[a], E[bb], E[c]
        s = [sp.expand(p+q+r) for p, q, r in zip(b(x, b(y, z)), b(y, b(z, x)), b(z, b(x, y)))]
        assert all(t == 0 for t in s), (a, bb, c, s)
    return b

def form_matrix(dim, b, xi):
    E = [[1 if r == c else 0 for c in range(dim)] for r in range(dim)]
    return sp.Matrix(dim, dim, lambda i, j: sum(xi[k]*b(E[i], E[j])[k] for k in range(dim)))

def pf(M):
    n = M.shape[0]
    if n == 0: return sp.Integer(1)
    tot = 0
    for j in range(1, n):
        if M[0, j] == 0: continue
        idx = [k for k in range(n) if k not in (0, j)]
        tot += (-1)**(j+1)*M[0, j]*pf(M.extract(idx, idx))
    return sp.expand(tot)

s, t, r = sp.symbols('s t r')
print("== (1) Example 5.7: g(s,t) = g0(s,t) +_omega R Z ==")
# basis X1..X6 -> 0..5, Z -> 6
br = {(5, 4): {2: s}, (5, 3): {1: s+t}, (4, 3): {0: t}}
br = {(min(i, j), max(i, j)): {k: (c if i < j else -c) for k, c in d.items()} for (i, j), d in br.items()}
# central extension by omega(X1,X6)=omega(X2,X5)=omega(X3,X4)=1
for (i, j) in [(0, 5), (1, 4), (2, 3)]:
    br.setdefault((i, j), {})[6] = 1
b = bracket_matrix_check(7, br)
print("Jacobi holds for g(s,t) (so omega is a 2-cocycle on g0(s,t))")
xi = list(sp.symbols('x1:7')) + [r]
M = form_matrix(7, b, xi).extract(list(range(6)), list(range(6)))
P = sp.factor(pf(M))
print("Pf of B_xi on g/z:", P, "-> depends only on r = xi(Z): generic orbits flat iff r != 0")
# same family presented on the FIXED free 2-step algebra n: [Y6,Y5]=Y3,[Y6,Y4]=Y2,[Y5,Y4]=Y1,
# cocycle omega_{s,t} = t e1^e6 + (s+t) e2^e5 + s e3^e4 (pull-back along Y_i -> X_i (i>=4), Y3->sX3, Y2->(s+t)X2, Y1->tX1)
brn = {(5, 4): {2: 1}, (5, 3): {1: 1}, (4, 3): {0: 1}}
brn = {(min(i, j), max(i, j)): {k: (c if i < j else -c) for k, c in d.items()} for (i, j), d in brn.items()}
for (i, j), c in [((0, 5), t), ((1, 4), s+t), ((2, 3), s)]:
    brn.setdefault((i, j), {})[6] = c
bn = bracket_matrix_check(7, brn)
Mn = form_matrix(7, bn, xi).extract(list(range(6)), list(range(6)))
print("fixed-n presentation: Jacobi ok; Pf =", sp.factor(pf(Mn)), "(nonzero for r,s,t,s+t != 0)")

print("== (2) Metivier family n_a: V = R^8, z = R^2 ==")
a = sp.symbols('a', positive=True)
# W1 = C^2 with complex symplectic Omega(z,w) = z1 w2 - z2 w1, valued in C = R^2.
# real coords on W: (u1,v1,u2,v2) with z_k = u_k + i v_k
# Omega real part: u1u2' - v1v2' - u2u1' + v2v1' ; imag: u1v2' + v1u2' - u2v1' - v2u1'
def omega_parts(off):
    u1, v1, u2, v2 = off, off+1, off+2, off+3
    re = {(u1, u2): 1, (v1, v2): -1}
    im = {(u1, v2): 1, (v1, u2): 1}
    return re, im
br2 = {}
re1, im1 = omega_parts(0); re2, im2 = omega_parts(4)
Zr, Zi = 8, 9
for (i, j), c in re1.items(): br2.setdefault((i, j), {})[Zr] = c
for (i, j), c in im1.items(): br2.setdefault((i, j), {})[Zi] = c
# second copy: beta2 = phi o Omega, phi = diag(1,a)
for (i, j), c in re2.items(): br2.setdefault((i, j), {})[Zr] = c
for (i, j), c in im2.items(): br2.setdefault((i, j), {})[Zi] = a*c
b2 = bracket_matrix_check(10, br2)
l1, l2 = sp.symbols('l1 l2', real=True)
xi2 = [0]*8 + [l1, l2]
M2 = form_matrix(10, b2, xi2).extract(list(range(8)), list(range(8)))
P2 = sp.factor(pf(M2))
print("Pf(B_lambda) =", P2)
print("Metivier (Pf != 0 for lambda != 0): both factors positive definite for a>0")
# invariant rho: eigenvalue ratio of Q1^{-1} Q2
Q1 = sp.Matrix([[1, 0], [0, 1]]); Q2 = sp.Matrix([[1, 0], [0, a**2]])
print("eigenvalues of Q1^-1 Q2:", list((Q1.inv()*Q2).eigenvals().keys()), "-> rho = a^2 (up to inversion)")
