"""Rational comparisons for the filtered six-contact cuts."""
from fractions import Fraction as F
from math import isqrt
if not __debug__:
    raise RuntimeError("Enable assertions")

V = F(".79313")
alpha = (1-V)/3
R = (1-alpha)/(2*alpha)
g4 = (F(".8460376")-V)/(3*F(".8460376"))
g5 = (F(".796")-V)/(3*F(".796"))
assert (3+6*V)*(6*V-3)**2 > 24


def p_bound(d2,P):
    assert 0 < P < 1 and d2 < 4*P/(1+P)**2


def root(x):
    N = 10**20
    a = isqrt(x*N*N//1)
    return F(a,N), F(a+1,N)


def support(r,g,slope,extra=0,limit=1):
    C=(1-root(1-r)[0])**2
    assert (2/(1+root(1-r)[0])-1)**2*(1-2*alpha)<g
    for c in (1,R):
        a=-c*C+r*slope
        b=c*(C+r*(g-extra))-slope*(1+r/3)
        d=-c*(g-extra)+slope/3
        assert a<0
        if limit==1:
            assert b*b<4*a*d
        else:
            assert b+2*a*limit>0
            assert (a*limit+b)*limit+d<0


def singleton():
    support(F(".133248"),g5,F(".00313942"))
    print("Every physical weight exceeds 0.133248.")


def pair():
    low,r,s = F(".44098"),F(".45605"),F(".468")
    p_bound((low/(2-low))**2,g4)
    h0,h1=1-root(1-low)[1],1-root(1-r)[0]
    k=1-root(1-s+low)[0]
    x=F(".04")
    assert k < 2*(h0-h1*h1)*x
    extra=k*k/(4*(1-r))
    support(r,g4,F(".06147"))
    support(r,g4,F(".06147"),extra,x)
    m=s-r
    assert m<s/2
    k=F(".855")
    d2=((1-k)**2*s**2/4+4*k*m*r)/(2-(1-k)*s/2)**2
    P,M=F(".0012835"),F(".000086")
    p_bound(d2,P)
    assert (root((1+P)/(1-(1-k)*s/4))[1]-1)**2 < M
    assert P*(1-2*alpha) < g5 and (1-alpha)*P+alpha*M < g5
    print("Every pair sum exceeds 0.468.")


if __name__ == "__main__":
    singleton()
    pair()
