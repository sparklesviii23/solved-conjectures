"""Directed rational bounds on deletion, selective acceptance and binary repair."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache

SCALE=10**14
V=F(3,4)
B=F(1689,2000)
def root(x,upper=False):
    x=F(x)
    n=isqrt(x.numerator*SCALE**2//x.denominator)
    assert F(n,SCALE)**2<=x<F(n+1,SCALE)**2
    return F(n+int(upper),SCALE)

def corners(lo,hi):
    return [tuple([lo]*n+[hi]*(4-n)+[3-n*lo-(4-n)*hi]) for n in range(5)
            if lo<=3-n*lo-(4-n)*hi<=hi]

@lru_cache(maxsize=16384)
def bound(lo,hi,b=B,v=V):
    """Uniform on the box intersected with sum c=3. Return upper mass overhead."""
    if not 0<lo<=F(3,5)<=hi<1:return None
    vertices=corners(lo,hi)
    assert vertices
    k=1/b-1
    threshold=1/v-1
    lam=1/(2+min(sum(root(1-c) for c in pt) for pt in vertices))
    gh=1/root(1-hi)-1
    gl=1/root(1-lo,True)-1
    A=lam*((1+2*b)*gh-(1-b)*gl)/b
    assert A>0
    # Weighted Jensen for r-r^2, with mean of r^2 at least m.
    m=1-max(sum(c*c for c in pt) for pt in vertices)/3
    avg=k+3*lam*(root(m,True)-m if m>=F(1,4) else F(1,4))
    ct=min(hi,max(F(0),1-(threshold-k)/A))
    hinge=max(sum(max(F(0),k+A*(1-c)-threshold) for c in pt) for pt in vertices)
    return avg+ct*hinge/threshold

if __name__=='__main__':
    for w in (F(3,200),F(1,50),F(1,40),F(3,100)):
        for v in (V,F(75001,100000)):
            value=bound(F(3,5)-w,F(3,5)+w,B,v)
            print(w,v,'total added white mass upper bound',float(value),'allowed',1/v-1)
