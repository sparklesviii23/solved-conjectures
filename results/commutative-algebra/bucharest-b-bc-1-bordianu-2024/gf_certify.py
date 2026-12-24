"""Exact (rational) Bernstein certification of the two-variable polynomial
inequalities (A') and (B') used in proof_gf.md.

Notation: r = |w|, c = cos(theta),
  P(r,c) = |1+w|^2       = 1 + r^2 + 2 r c
  Q(r,c) = |1+w+w^2|^2   = 1 - r^2 + r^4 + 2 r (1+r^2) c + 4 r^2 c^2
(A')  beta in {1,2}, 0<=r<=1/10, -1<=c<=1:
      Q^beta * (1 - 2*C1*r^2 - 2*C2*r*(1-c)) - P^(1+beta)*(1-r)^2 >= 0
      (checked after dividing by r, which is an exact factor)
(B')  beta in {1,2}, r in [r_i, r_{i+1}], -1<=c<=1:
      Q^beta * (1 - 2*sigma_i) - P^(1+beta)*(1-r)^2 >= 0
A polynomial whose Bernstein coefficients on a box are all >= 0 is >= 0 on
the box. All arithmetic is exact (sympy rationals / Python Fractions).
"""
import sympy as sp
from fractions import Fraction as Fr
from math import comb
import sys, cmath, random

r, c, x, y = sp.symbols('r c x y')
P = 1 + r**2 + 2*r*c
Q = 1 - r**2 + r**4 + 2*r*(1+r**2)*c + 4*r**2*c**2

# sanity: P, Q are |1+w|^2 and |1+w+w^2|^2 for w = r e^{i theta}
random.seed(1)
for _ in range(200):
    rr = random.random(); th = random.uniform(-3.2, 3.2)
    w = rr*cmath.exp(1j*th); cc = cmath.cos(th).real
    assert abs(abs(1+w)**2 - float(P.subs({r: rr, c: cc}))) < 1e-12
    assert abs(abs(1+w+w*w)**2 - float(Q.subs({r: rr, c: cc}))) < 1e-12

def poly_coeffs(expr, a1, b1, a2, b2):
    e = sp.expand(expr.subs({r: a1 + (b1-a1)*x, c: a2 + (b2-a2)*y}, simultaneous=True))
    pol = sp.Poly(e, x, y)
    n1 = pol.degree(x); n2 = pol.degree(y)
    p = [[Fr(0)]*(n2+1) for _ in range(n1+1)]
    for (i, j), v in pol.terms():
        v = sp.Rational(v); p[i][j] = Fr(int(v.p), int(v.q))
    return p, n1, n2

def bernstein(p, n1, n2):
    b = [[Fr(0)]*(n2+1) for _ in range(n1+1)]
    for I in range(n1+1):
        for J in range(n2+1):
            s = Fr(0)
            for i in range(I+1):
                ci = Fr(comb(I, i), comb(n1, i))
                for j in range(J+1):
                    if p[i][j]:
                        s += ci*Fr(comb(J, j), comb(n2, j))*p[i][j]
            b[I][J] = s
    return b

def certify(expr, box, depth=0, maxdepth=16, stats=None):
    a1, b1, a2, b2 = box
    p, n1, n2 = poly_coeffs(expr, a1, b1, a2, b2)
    B = bernstein(p, n1, n2)
    mn = min(min(row) for row in B)
    if mn >= 0:
        stats['boxes'] += 1
        return True
    if depth >= maxdepth:
        print('FAILED on box', box, float(mn)); return False
    if (b1-a1)*10 >= (b2-a2):
        mid = (a1+b1)/2
        return certify(expr, (a1, mid, a2, b2), depth+1, maxdepth, stats) and \
               certify(expr, (mid, b1, a2, b2), depth+1, maxdepth, stats)
    mid = (a2+b2)/2
    return certify(expr, (a1, b1, a2, mid), depth+1, maxdepth, stats) and \
           certify(expr, (a1, b1, mid, b2), depth+1, maxdepth, stats)

C1 = sp.Rational(3, 2); C2 = sp.Rational(1, 2); RS = sp.Rational(1, 10)
INTERVALS = [  # (r_i, r_{i+1}, sigma_i)
    ('1/10', '3/25', '17/1000'),
    ('3/25', '3/20', '23/1000'),
    ('3/20', '1/5', '35/1000'),
    ('1/5', '1/4', '62/1000'),
    ('1/4', '3/10', '95/1000'),
    ('3/10', '7/20', '11/100'),
    ('7/20', '2/5', '12/100'),
    ('2/5', '9/20', '11/100'),
    ('9/20', '51/100', '9/100'),
]

if __name__ == '__main__':
    ok = True
    print("(A') C1=%s C2=%s r in [0,%s]" % (C1, C2, RS))
    for beta in (1, 2):
        N = sp.expand(Q**beta*(1 - 2*C1*r**2 - 2*C2*r*(1-c)) - P**(1+beta)*(1-r)**2)
        assert sp.expand(N.subs(r, 0)) == 0
        M = sp.expand(sp.cancel(N/r))
        st = {'boxes': 0}
        res = certify(M, (sp.Integer(0), RS, sp.Integer(-1), sp.Integer(1)), stats=st)
        print('  beta=%d : %s (%d boxes)' % (beta, res, st['boxes'])); ok &= res
    print("(B')")
    for a, bb, s in INTERVALS:
        a = sp.Rational(a); bb = sp.Rational(bb); s = sp.Rational(s)
        for beta in (1, 2):
            N = sp.expand(Q**beta*(1 - 2*s) - P**(1+beta)*(1-r)**2)
            st = {'boxes': 0}
            res = certify(N, (a, bb, sp.Integer(-1), sp.Integer(1)), stats=st)
            print('  r in [%s,%s] sigma=%s beta=%d : %s (%d boxes)' % (a, bb, s, beta, res, st['boxes']))
            ok &= res
    print('ALL CERTIFIED' if ok else 'CERTIFICATION FAILED')
    sys.exit(0 if ok else 1)
