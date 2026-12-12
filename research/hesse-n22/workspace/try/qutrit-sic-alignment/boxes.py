"""Directed integer interval arithmetic. No external dependencies."""
from math import isqrt
S=1<<96
class B:
    __slots__=('l','h')
    def __init__(self,l,h=None):
        if h is None:l=h=l*S
        assert type(l) is type(h) is int and l<=h
        self.l=l;self.h=h
    def __add__(a,b):
        b=r(b)
        return B(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):return B(-a.h,-a.l)
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return b+-a
    def __mul__(a,b):
        b=r(b)
        p=[a.l*b.l,a.h*b.l,a.l*b.h,a.h*b.h]
        return B(min(p)//S,-(-max(p)//S))
    __rmul__=__mul__
    def inv(a):
        if a.l<=0:raise Wide('division',a)
        return B(S*S//a.h,-(-S*S//a.l))
    def __truediv__(a,b):return a*r(b).inv()
    def __rtruediv__(a,b):return b*a.inv()
    def __abs__(a):return B(max(0,a.l,-a.h),max(-a.l,a.h))
    def sq(a):
        t=abs(a)
        return t*t
    def __repr__(a):return str((a.l/S,a.h/S))
    def lo(a):return B(a.l,a.l)
    def hi(a):return B(a.h,a.h)
def r(x):return x if isinstance(x,B) else B(x)
def root(x):
    x=r(x)
    if x.l<0:raise Wide('sqrt',x)
    return B(isqrt(x.l*S),isqrt(x.h*S)+1)
def low(a,b):
    a,b=r(a),r(b)
    return B(min(a.l,b.l),min(a.h,b.h))
def high(a,b):
    a,b=r(a),r(b)
    return B(max(a.l,b.l),max(a.h,b.h))
def seg(a,b):return B(r(a).l,r(b).h)
class Wide(Exception):pass
def less(a,b,tag):
    if r(a).h>=r(b).l:raise Wide(tag,a,b)
