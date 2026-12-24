import sys, sympy as sp
sys.path.insert(0, '.')
from hilb_a2 import *
t1, t2 = sp.Rational(2, 7), sp.Rational(5, 3)
z1, z2, Q1, Q2 = sp.symbols('z1 z2 Q1 Q2')
def ee(cpoly, n, kind='e'):
    poly = sp.Poly(sp.expand(cpoly * z1**10 * z2**10), z1, z2)
    tot = {}
    for (i, j), c in poly.terms():
        i -= 10; j -= 10
        c = c
        if kind == 'e':
            A = e_matrix(i, n + 1, t1, t2); B = e_matrix(j, n, t1, t2)
        else:
            A = f_matrix(i, n, t1, t2); B = f_matrix(j, n + 1, t1, t2)
        tot = lin((1, tot), (c, compose(A, B)))
    return max([abs(v) for v in tot.values()] + [0])
q1, q2 = t1, t2; q = q1 * q2
variants = {
 'A': (z1 - z2*q1)*(z1 - z2*q2)*(z2 - z1*q),
 'B': (z2 - z1*q1)*(z2 - z1*q2)*(z1 - z2*q),
 'A^-1': (z1 - z2/q1)*(z1 - z2/q2)*(z2 - z1/q),
 'B^-1': (z2 - z1/q1)*(z2 - z1/q2)*(z1 - z2/q),
}
for kind in ['e', 'f']:
    for name, cub in variants.items():
        res = []
        for (a, b) in [(0, 0), (1, 0), (2, -1), (0, -2)]:
            s = z1**a * z2**b + z1**b * z2**a
            res.append(max(ee(s * cub, n, kind) for n in range(3)))
        print(kind, name, [float(r) for r in res])
