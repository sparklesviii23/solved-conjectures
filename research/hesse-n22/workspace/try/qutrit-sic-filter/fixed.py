"""Outward enclosure for filtered singular value inequalities. Standard library."""
from math import isqrt
from fractions import Fraction as F
import sys
if not __debug__:raise RuntimeError('Assertions required')
S=10**19

def down(x):
    t=F(x)
    return t.numerator*S//t.denominator
def up(x):
    return -down(-F(x))
def box(a,b=None):
    if isinstance(a,J):return a
    return J(down(a),up(a if b is None else b))
class J:
    __slots__=('l','h')
    def __init__(self,l,h):
        assert type(l) is int and type(h) is int and l<=h
        self.l=l;self.h=h
    def __repr__(self):return f'[{self.l/S:.9g},{self.h/S:.9g}]'
    def __neg__(a):return J(-a.h,-a.l)
    def __add__(a,b):
        if type(b) is int:return J(a.l+S*b,a.h+S*b)
        return J(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return b+-a
    def __mul__(a,b):
        if type(b) is int:
            return J(a.l*b,a.h*b) if b>=0 else J(a.h*b,a.l*b)
        if a.l>=0 and b.l>=0:return J(a.l*b.l//S,-(-a.h*b.h//S))
        m=(a.l*b.l,a.h*b.l,a.l*b.h,a.h*b.h)
        return J(min(m)//S,-(-max(m)//S))
    __rmul__=__mul__
    def __truediv__(a,b):
        if type(b) is int and b>0:return J(a.l//b,-(-a.h//b))
        return a*(box(1)/b) if type(b) is int else a*b.inv()
    def __rtruediv__(a,b):return a.inv()*b
    def inv(a):
        assert a.l>0
        return J(S*S//a.h,-(-S*S//a.l))
    def sq(a):
        lo=0 if a.l<=0<=a.h else min(a.l*a.l,a.h*a.h)
        return J(lo//S,-(-max(a.l*a.l,a.h*a.h)//S))
    def rt(a):
        assert a.l>=0
        return J(isqrt(S*a.l),isqrt(S*a.h)+1)
    def pos(a):return J(max(0,a.l),max(0,a.h))
    def mn(a,b):return J(min(a.l,b.l),min(a.h,b.h))
    def mx(a,b):return J(max(a.l,b.l),max(a.h,b.h))
