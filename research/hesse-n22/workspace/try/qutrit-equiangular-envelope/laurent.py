"""Verify the plane coordinates as Laurent identities in the unit phase w."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import plane as p
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Assertions required')
class L(dict):
    def __init__(self,a=0):
        z=a if isinstance(a,dict) else {0:a}
        super().__init__((k,p.num(c)) for k,c in z.items() if c)
    def __add__(self,a):
        b=dict(self)
        for k,t in L(a).items():b[k]=b.get(k,0)+t
        return L(b)
    __radd__=__add__
    def __neg__(self):return L({k:-t for k,t in self.items()})
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return x+(-self)
    def __mul__(self,a):
        b={}
        for i,s in self.items():
            for j,t in L(a).items():b[i+j]=b.get(i+j,0)+s*t
        return L(b)
    __rmul__=__mul__
    def star(self):return L({-k:t for k,t in self.items()})
def f(poly,z):
    a=L()
    for c in poly.v[::-1]:a=a*z+c
    return a
def inner(a,b):return sum(u.star()*v for u,v in zip(a,b))
def form(a,C,b):
    return sum(a[i]*C[i][j]*b[j].star() for i in range(2) for j in range(2))
def verify():
    w=L({1:1});s=w.star();r=(w+s)*F(1,2)
    z=s*s*s;t=f(p.t,r)
    assert not 2*t-z-z.star()
    # The actual columns have the following entries divided by sqrt(2).
    v=((L(1),w,L()),(L(),w,w*w),(L(1),L(),s))
    for j in range(3):assert not inner(v[j],v[j])-2
    assert not inner(v[0],v[1])-1 and not inner(v[0],v[2])-1
    assert not inner(v[1],v[2])-z
    print("triple Gram verified")
    # Row one on the plane, row two multiplied by sqrt(2).
    a=[inner((L(1),-w,L()),q)*F(1,2) for q in v[1:]]
    b=[q[2] for q in v[1:]]
    u=f(p.u,t);g=L(p.p0)+z*p.p1+z.star()*p.pm+z*z*p.p2
    C=[[u,g],[g.star(),u]]
    assert not form(a,C,a)-f(p.U,t)
    assert not form(b,C,b)-2*f(p.V,t)
    # R01 times sqrt(2) is -2(1-conj w)/9.
    assert not form(a,C,b)+f(p.L,r)*F(2,9)*(1-s)
    assert not (1-s)*(1-w)*F(2,9)-f(p.A,r)-p.a
    assert not (1-s)*(1-w)*F(2,81)-(1-r)*F(4,81)
    print("both diagonals, complex off-diagonal and squared norm verified")
    print("PASS")
if __name__=="__main__":verify()
