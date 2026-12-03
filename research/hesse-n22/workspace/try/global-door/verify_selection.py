"""Exact spectral-selection certificates. Python 3 standard library."""
from fractions import Fraction as F
from math import comb, isqrt
from functools import lru_cache

SCALE=1<<68
@lru_cache(None)
def sqrt_lower(value):
    assert value>=0
    return F(isqrt((value.numerator*SCALE**2)//value.denominator),SCALE)

def determinant_gate(d,n,score,minimum_det=None):
    threshold=minimum_det or F(n**d,d**d*comb(n,d))
    for k in range(1,d):
        lo,hi=F(0),F(1)
        for _ in range(50):
            mid=(lo+hi)/2
            other=(d-k*mid)/(d-k)
            if mid**k*other**(d-k)<threshold:
                lo=mid
            else:
                hi=mid
        high=(d-k*hi)/(d-k)
        assert (k*sqrt_lower(lo)+(d-k)*sqrt_lower(high))**2>d*score

def qutrit():
    vis=F(3173,4000)
    L=1+2*vis
    cut=F(323,200)
    D=1/(F(5,2)-F(5,6)*(cut-F(3,2)))
    determinant_gate(3,6,L,D)
    determinant_gate(3,5,1+2*F(8163,10000))
    a=(L-1)**2/4-F(1,3)
    A=a*a/(4*L)-F(1,27)
    B=a/(4*L)+F(1,6)
    C=1/(16*L)
    f=lambda x:A*x**3+B*x+C/x
    assert a>0 and A<0 and C>0
    assert 12*A+B<0 and 12*A+2*C/8<0 # f decreasing and concave on [2,infty)
    assert f(F(3)) < -F(1,6) # |det(unit traceless Hermitian)| <= 1/sqrt(54)
    x0=F(2638,1000)
    assert 4*x0*x0*(cut/5)<9 and f(x0)<0 and 2*x0-3>2
    return str(vis)

def ququart():
    vis=F(489,625) # .7824
    L=1+3*vis
    determinant_gate(4,7,1+3*F(7861,10000))
    # Eight-ray frame with small dispersion or a concentrated weight vector.
    variance=F(1,2000000)
    cap=F(4291,10000)
    assert F(3,14)*(2+variance)/(1-F(1,2000))**2<cap
    determinant_gate(4,8,L,1/(70*((16-F(291,100))/56)**2))
    hest=lambda r,s:sqrt_lower(cap/(2+2*r*r+s*s))
    stack=[(F(0),F(1),F(0),F(1),0)]
    leaves=0
    while stack:
        r,R,s,S,depth=stack.pop()
        if r+s>1:continue
        lo=hest(R,S); hi=hest(r,s)+F(1,SCALE)
        lower=(1+s/2,-1+s/2,r-S/2,-R-S/2)
        eig=[F(1,2)+min(x*lo,x*hi) for x in lower]
        if min(eig)>0 and sum(map(sqrt_lower,eig))**2>2*L:
            leaves+=1
            continue
        assert depth<40
        if R-r>=S-s:
            m=(r+R)/2
            stack.extend(((r,m,s,S,depth+1),(m,R,s,S,depth+1)))
        else:
            m=(s+S)/2
            stack.extend(((r,R,s,m,depth+1),(r,R,m,S,depth+1)))
    return str(vis),leaves

if __name__=="__main__":
    print("Qutrit, up to six labels, equal-trace isotropic costs:",qutrit())
    print("Ququart, up to seven labels, or eight rays satisfying the trace-dispersion gates, equal-trace isotropic costs:",ququart())
