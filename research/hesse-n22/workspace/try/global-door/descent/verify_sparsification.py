"""Exact arithmetic for the tetrahedron-times-identity witness calculation."""
from fractions import Fraction as F

# Elements of Q(sqrt(3)), represented as ordered coefficient pairs.
def pair(x):
    return x if isinstance(x, tuple) else (F(x), F(0))

def add(x, y):
    a, b = pair(x); c, d = pair(y)
    return a+c, b+d

def mul(x, y):
    a, b = pair(x); c, d = pair(y)
    return a*c+3*b*d, a*d+b*c

def neg(x):
    a, b = pair(x)
    return -a, -b

def positive(x):
    a, b = pair(x)
    if a >= 0 and b >= 0:
        return a+b > 0
    if a < 0 and b < 0:
        return False
    return 3*b*b > a*a if b > 0 else a*a > 3*b*b

def verify():
    signs = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    assert [sum(r[i] for r in signs) for i in range(3)] == [0]*3
    for i,r in enumerate(signs):
        for j,s in enumerate(signs):
            overlap = (1+F(sum(a*b for a,b in zip(r,s)),3))/2
            assert overlap == (1 if i==j else F(1,3))
    assert F(2,3)/4+F(1,3)/2 == F(1,3)
    # Scale eigenvalues by 6. Interpolate sqrt(y) at 1 (double) and 3.
    c = (F(-1,2), F(1,4))  # (sqrt(3)-2)/4
    assert positive(neg(c))
    assert add(F(1,2),mul(c,mul((1,1),(1,1))))==pair(0)
    q = lambda y: add(1+F(y-1,2),mul(c,(y-1)**2))
    assert q(1)==pair(1) and q(3)==(0,1)
    assert 3*F(1,6)+F(1,2)==1
    assert 3*F(1,6)**2+F(1,2)**2==F(1,3)
    # Sum of square roots of the attaining spectrum, squared.
    roof=mul(mul(add(3,(0,1)),add(3,(0,1))),F(1,6))
    assert roof==(2,1)
    assert add(2,mul(2,(0,F(1,2))))==roof
    assert positive(add(4,neg(roof)))
    print("Exact roof 2+sqrt(3), rank-pattern roof 4, visibility sqrt(3)/2")

if __name__=='__main__':
    verify()
