# Negative controls for verify_sl2.py: the checks must fail when they should.
import sympy as sp
import verify_sl2 as V
a, b, h = V.a, V.b, V.h
p = 5
one = {(0, 0): sp.Integer(1)}
X = one
for _ in range(p): X = V.left_v(X, a, b)
X = V.reduce(X, p)
vv = V.reduce(V.left_v(one, a, b), p)
for label, c in [("c=(a^2+b)^2+1", sp.expand((a**2+b)**2 + 1)), ("c=a^2+b", a**2 + b)]:
    D = dict(X)
    for key, P in vv.items(): V.add(D, key, -c*P)
    print("p=5 wrong constant", label, "gives zero difference:", len(V.reduce(D, p)) == 0)
# PBW control: replace v by an element of b (here h + e, i.e. no f-component) -> must not be bijective.
def left_w(X, al, be):
    Y = V.left_h(X)
    for key, P in V.left_e(X).items(): V.add(Y, key, P)
    return Y
V.left_v = lambda X, al, be: left_w(X, al, be)
print("p=3 control with w=h+e in b: bijective?", V.check_pbw(3, 0, 0))
