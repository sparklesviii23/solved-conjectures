"""Exact Hesse support from the one-parameter pencil. Standard library only."""
from fractions import Fraction as Q
from math import comb
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from triple_pencil import pencil, times, add, sub, det, inverse_bernstein

def cubic(x): return 9*x*x*x-72*x*x+144*x-64

class K:
    """The real root of the score cubic in (5.17,5.18), in power basis."""
    def __init__(self,*xs):
        self.v=(xs[0].v if len(xs)==1 and isinstance(xs[0],K) else tuple(Q(x) for x in list(xs)+[0]*(3-len(xs))))
    def __add__(self,o): return K(*(a+b for a,b in zip(self.v,K(o).v)))
    __radd__=__add__
    def __neg__(self):return K(*[-a for a in self.v])
    def __sub__(self,o):return self+-K(o)
    def __rsub__(self,o):return K(o)+-self
    def __mul__(self,o):
        p=[Q(0)]*5
        for i,a in enumerate(self.v):
            for j,b in enumerate(K(o).v):p[i+j]+=a*b
        for i in (4,3):
            for j,a in enumerate([Q(64,9),-16,8]):p[i-3+j]+=p[i]*a
        return K(*p[:3])
    __rmul__=__mul__
    def __truediv__(self,o): return self*(1/Q(o))
    def __pow__(self,n):
        v=K(1)
        for _ in range(n):v*=self
        return v
    def __eq__(self,o): return self.v==K(o).v
    def positive(self):
        lo=Q("5.172513655429");hi=Q("5.172513655430")
        assert cubic(lo)<0<cubic(hi)
        def weight(a,p): return a*(lo if a>=0 else hi)**p
        return sum(weight(a,j) for j,a in enumerate(self.v))>0

def minors(x,y,m):
    A,B,R=pencil()
    M=[[sub(add(times(add(R[i][j],times(B[i][j],y)),m),((x-2-y+m*y*y)*int(i==j),0)),A[i][j]) for j in range(3)] for i in range(3)]
    out=[]
    for n in range(1,4):
        real,imag=det([row[:n] for row in M[:n]])
        assert imag==0
        out.append(real)
    return out

def coeff(x,y):
    p=[minors(x,y,i)[-1] for i in range(4)]
    a=(p[3]-3*p[2]+3*p[1]-p[0])/6
    b=(p[2]-2*p[1]+p[0])/2-3*a
    return a,b,p[1]-p[0]-a-b,p[0]

def disc(a,b,c,d):
    return b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d

def verify():
    x=K(0,1); critical=(x-2)/2
    assert cubic(x)==0
    def qq(y):
        return (4*y**4+(16-8*x)*y**3+(6*x*x-30*x+27)*y*y+
                    (2*x*x-7*x+Q(70,9))*y+Q(917,4)*x*x-Q(5843,9)*x+Q(949,3))
    # Polynomial identities by interpolation: raw discriminant degree <= 18.
    for i in range(19):
        y=Q(i,8)
        a,b,c,d=coeff(x,y)
        assert a==y*y*(y*y-3)**2
        assert d==(x-2-y)*((x-2-y)**2-3)
        assert disc(a,b,c,d)==27*y*y*(y*y-3)**2*(y-critical)**2*qq(y)
    q_vals=[qq(Q(7*i,16)) for i in range(5)]
    assert all(sum(w*v for w,v in zip(row,q_vals)).positive() for row in inverse_bernstein(4))
    # 1, 1.5 and 1.7 lie in the three distinct cells cut by
    # x-2-sqrt(3) and (x-2)/2 in (0,sqrt(3)).
    for y,mu in ((1,0),(Q(3,2),Q(1,5)),(Q(17,10),Q(9,10))):
        assert all(v.positive() for v in minors(x,y,mu))
    assert (x-3).positive() and ((x-3)**2-3).positive()
    assert (x-Q(7,2)).positive() and (3-(x-Q(7,2))**2).positive()
    assert (critical-Q(3,2)).positive() and (Q(17,10)-critical).positive() and Q(17,10)**2<3
    assert ((x-2)**2-3).positive() and (x-2).positive()
    # At y* there is a double root of nullity one. No real µ makes M positive definite.
    mu=-9*(x*x-6*x+4)/8
    a,b,c,d=coeff(x,critical)
    assert a*mu**3+b*mu**2+c*mu+d==0 and 3*a*mu**2+2*b*mu+c==0
    assert 6*a*mu+2*b!=0 and minors(x,critical,mu)[1].positive()
    return "exact Hesse PVM support = x/2, 9x³−72x²+144x−64=0, 5.172513655429<x<5.172513655430"

if __name__=='__main__':print(verify())
