"""Reproduce the certificate with exact rational interval arithmetic, stdlib only."""
from dataclasses import dataclass
from fractions import Fraction as R
from math import factorial, floor, ceil

@dataclass(frozen=True)
class I:
    lo: R
    hi: R

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("unordered interval")

    def __add__(s, t):
        t = i(t)
        return I(s.lo + t.lo, s.hi + t.hi)

    __radd__ = __add__

    def __neg__(s):
        return I(-s.hi, -s.lo)

    def __sub__(s, t):
        return s + (-i(t))

    def __rsub__(s, t):
        return i(t) + (-s)

    def __mul__(s, t):
        t = i(t)
        corners = [u*v for u in (s.lo,s.hi) for v in (t.lo,t.hi)]
        return I(min(corners), max(corners))

    __rmul__ = __mul__

    def __truediv__(s, k):
        if not isinstance(k, int) or k <= 0:
            raise ValueError("positive integer denominator required")
        return I(s.lo/k, s.hi/k)

def i(a,b=None):
    if isinstance(a,I):
        return a
    return I(R(a), R(a if b is None else b))

def exp_box(x):
    if not (0 <= x.lo <= x.hi <= 1):
        raise ValueError("Taylor tail estimate requires arguments in [0,1]")
    def partial(t):
        return sum(t**k/factorial(k) for k in range(21))
    # For q <= 1, each ratio from term 21 onward is at most 1/22.
    return I(partial(x.lo), partial(x.hi) + 2*x.hi**21/factorial(21))

def values(x,y):
    a,b=exp_box(x),exp_box(y)
    d=1-y; p=1-a*(1-x); q=1-b*d
    j=(y-x)*(1-a*(1-(x+y)/2))
    t=d-a*d*d+a*a*d*d*d/3
    k=d-(a+b)*d*d/2+a*b*d*d*d/3
    return p*q-q*j-k, (1-a*d)*(1-a*d)-y*p*p-t, q*p*p+b*t

def show(box):
    z=10**9
    return f'[{floor(box.lo*z)}/{z},{ceil(box.hi*z)}/{z}]'

def require(condition):
    if not condition: raise ArithmeticError("certificate failed")

def main():
    x=i(".6685",".6689"); y=i(".7399",".7403")
    a=exp_box(x); require(a.hi < 2)
    require((1-a*(1-x)).lo > R(".33"))
    require((y-x).hi < R(".08"))
    require((1-y).hi < R(".27"))
    corners = [
        ("F(left,top)", values(i(x.lo),i(y.hi))[0], -1, R("-.000060")),
        ("F(right,bottom)", values(i(x.hi),i(y.lo))[0], 1, R(".000046")),
        ("G(left,bottom)", values(i(x.lo),i(y.lo))[1], -1,R("-.000173")),
        ("G(right,top)", values(i(x.hi),i(y.hi))[1], 1,R(".000204"))]
    for name,value,sign,threshold in corners:
        print(name, show(value))
        require(value.hi<threshold if sign<0 else value.lo>threshold)
    w=values(x,y)[2]; v=values(i(".5"),y)[2]
    print("privileged payoff at Nash:",show(w))
    print("privileged payoff after deviation:",show(v))
    require(w.lo>R(".37070") and v.hi<R(".35968"))
    print("each ordinary player's gain strictly exceeds",R(".00551"))

if __name__ == "__main__":
    main()
