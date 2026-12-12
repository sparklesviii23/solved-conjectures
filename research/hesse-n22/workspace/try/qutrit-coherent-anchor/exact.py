"""Rational bounds for the conditional Hesse correction and its six-contact obstruction."""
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
    lo,hi=Q(9,10),Q(1)
    def f(x):return 8*x**3-6*x-1
    assert f(lo)<0<f(hi) and 24*lo**2-6>0
    for _ in range(90):
        t=(lo+hi)/2
        if f(t)<0:lo=t
        else:hi=t
    vh=(1+4*Interval(lo,hi))/6
    alpha=(1-vh)/3
    T=(3+6*vh).sqrt()
    r=Interval(Q(3,8)).sqrt()
    E=3*vh
    s=T+r
    den=s*s*s-Q(3,4)*T*T*s+T*T*T/8
    mag=T*T*(s*s/4+T*T/16-T*s/8)
    c=(E-r/T)*(E-r/T)*mag/(2*den*den)
    D=c-alpha
    assert Q(116743507072,10**13)<D.lo<D.hi<Q(116743507073,10**13)
    # Supporting witness, independently check the bounds used in the loss
    x=1/Interval(3).sqrt()
    h=(1-x*x).sqrt()
    k=3+x
    L=2*k-Q(4,3)
    q=(L-(L*L-Q(4,3)*k*k).sqrt())/(2*k*k)
    p=(1-2*q).sqrt()
    V=1-3*q
    g=(1-x+h/p)/2
    T=2*(1-2*q)+2*q*g
    b=Q(-4,5)
    assert (1-k*q).lo>0 and q.lo>0 and (alpha-q).lo>0
    assert 0<g.lo<g.hi<1
    assert (2*x+h*(p-1/p)).lo>0
    assert (T+2*b).lo>max(0,1+b)
    assert (T-1-g).lo>0
    assert (T+2*b-(1+2*Interval(2).sqrt()/3+g+3*b)).lo>0
    lam=(1+b-q*(2-g))/V
    tau=1-g-lam
    assert lam.lo>0 and tau.lo>0 and (1+tau-2*lam).lo>0
    B=D*(tau-1)
    m=-3*(alpha-q)*(1+tau)
    assert B.hi<Q(-9187,10**6)
    assert m.lo>Q(-6458,10**6)
    assert (m-B).lo>Q(27,10000)
    print("PASS 0.0116743507072 < D < 0.0116743507073")
    print("PASS six equal weights, B_k < -0.009187, every loss > -0.006458")
    print("PASS gap > 27/10000 in the uncorrected row inequality")
if __name__=="__main__":
    check()
