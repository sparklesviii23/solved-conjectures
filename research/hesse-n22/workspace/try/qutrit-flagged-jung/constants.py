"""Rational bounds for the matching tetrahedron support and one-heavy-contact cut."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:
    raise RuntimeError("run without -O")

class Interval:
    def __init__(self,lo,hi=None):
        self.lo=Q(lo); self.hi=Q(lo if hi is None else hi)
    def __add__(self,other):
        other=as_interval(other)
        return Interval(self.lo+other.lo,self.hi+other.hi)
    __radd__=__add__
    def __neg__(self):
        return Interval(-self.hi,-self.lo)
    def __sub__(self,other):
        return self+-as_interval(other)
    def __rsub__(self,other):
        return -self+other
    def __mul__(self,other):
        other=as_interval(other)
        vals=[a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Interval(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(self,other):
        other=as_interval(other)
        assert other.lo*other.hi>0
        return self*Interval(1/other.hi,1/other.lo)
    def __rtruediv__(self,other):
        return as_interval(other)/self
    def sqrt(self):
        T=10**24
        assert self.lo>=0
        return Interval(Q(isqrt(int(self.lo*T*T)),T),Q(isqrt(int(self.hi*T*T))+1,T))

def as_interval(a):
    return a if isinstance(a,Interval) else Interval(a)

def check():
    x=1/Interval(3).sqrt()
    h=(1-x*x).sqrt()
    k=3+x
    L=2*k-Q(4,3)
    q=(L-(L*L-Q(4,3)*k*k).sqrt())/(2*k*k)
    p=(1-2*q).sqrt()
    v=1-3*q
    g=(1-x+h/p)/2
    T=2*(1-2*q)+2*q*g
    b=Q(-4,5)
    lower=Q(79845220447136,10**14)
    assert lower<v.lo<v.hi<lower+Q(1,10**14)
    assert (1-k*q).lo>0 and q.lo>0 and p.lo>0
    assert 0<g.lo<g.hi<1
    assert (2*x+h*(p-1/p)).lo>0
    assert (T+2*b).lo>max(0,1+b)
    assert (T-1-g).lo>0
    assert (T+2*b-(1+2*Interval(2).sqrt()/3+g+3*b)).lo>0
    assert ((4-2*g)/3).lo>0
    print("PASS tetrahedral upper support, 0.79845220447136 < V < 0.79845220447137")
    kap=2*(v/p)*(v/p)-1
    assert 0<kap.lo<kap.hi<Q(1,2)
    smin=((1-kap)/2).sqrt()
    assert (smin-kap).lo>0 and (p*smin-q).lo>0
    print("PASS pair geometry, 0 < kappa < 1/2 and kappa < s_min")
    goal=Q(79313,100000)
    assert 8*((6*goal-1)/4)**3-6*((6*goal-1)/4)-1>0
    alpha=(1-goal)/3
    c=1-2*alpha
    eps=Q(1,1220)
    K=(1+eps-2*alpha)/(4*alpha)
    D=c*(1-alpha)/alpha
    B=(1-c)*c*K-D*alpha
    assert max(c*K,(D+B)**2/(4*D))<Q(27,10)
    assert lower*(1-3*eps*Q(27,10))>goal
    print("PASS strict contact exclusion at 79313/100000 for max weight >= 1219/1220")
if __name__=="__main__":
    check()
