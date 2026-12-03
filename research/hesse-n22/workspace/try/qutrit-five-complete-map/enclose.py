"""Directed fixed-point intervals and pure second derivatives."""
from math import isqrt
from fractions import Fraction as F
S=1<<72
class I:
    def __init__(self,l,h):self.l,self.h=l,h
    @classmethod
    def box(cls,a,b=None):
        x,y=F(a)*S,F(a if b is None else b)*S
        return cls(x.__floor__(),y.__ceil__())
    def __neg__(a):return I(-a.h,-a.l)
    def __add__(a,b):
        b=interval(b);return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b):return a+-interval(b)
    def __rsub__(a,b):return interval(b)+-a
    def __mul__(a,b):
        b=interval(b);p=[a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h]
        return I(min(p)//S,-(-max(p)//S))
    __rmul__=__mul__
    def inv(a):
        assert a.l*a.h>0
        return I(S**2//a.h,-(-S**2//a.l))
    def __truediv__(a,b):return a*interval(b).inv()
    def __rtruediv__(a,b):return interval(b)*a.inv()
    def sqrt(a):
        assert a.l>=0,(a.l/S,a.h/S)
        return I(isqrt(a.l*S),isqrt(a.h*S)+1)
    def mag(a):return F(max(a.h,-a.l),S)
def interval(x):return x if isinstance(x,I) else I.box(x)
class Jet:
    def __init__(self,v,d=0,h=0):self.v,self.d,self.h=map(interval,(v,d,h))
    def __neg__(a):return Jet(-a.v,-a.d,-a.h)
    def __add__(a,o):
        b=jet(o);return Jet(a.v+b.v,a.d+b.d,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b):return a+-jet(b)
    def __rsub__(a,b):return jet(b)+-a
    def __mul__(a,o):
        b=jet(o);return Jet(a.v*b.v,a.d*b.v+a.v*b.d,a.h*b.v+2*a.d*b.d+a.v*b.h)
    __rmul__=__mul__
    def inv(a):
        r=a.v.inv()
        return Jet(r,-a.d*r*r,(2*a.d*a.d*r-a.h)*r*r)
    def __truediv__(a,b):return a*jet(b).inv()
    def __rtruediv__(a,b):return jet(b)*a.inv()
    def sqrt(a):
        r=a.v.sqrt();d=a.d/(2*r);return Jet(r,d,(a.h-2*d*d)/(2*r))
def jet(x):return x if isinstance(x,Jet) else Jet(x)
def upper_root(x):return F(I.box(x).sqrt().h,S)
