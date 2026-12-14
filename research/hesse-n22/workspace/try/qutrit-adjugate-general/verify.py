"""Exact box proof of the adjugate selection estimate. No third-party packages."""
import sys
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
if not __debug__:raise RuntimeError('Assertions required')
v=F(1587,2000)
c0=F(29,198)
nu0=F(4,297)
z0=F(931,2376)
assert F(3,8)+F(45,2)*nu0**2+4*(F(2,9)-c0)**2-9*(F(1,6)+nu0-c0)**2==z0
assert 45*nu0-18*(F(1,6)+nu0-c0)==0 and c0<F(2,9)
t=F(291,500)
c=(1+t/2)/(1+t)**2
a=3*t/2-2*c*t*t+(c*t**4-t**3/2)*F(189,64)
assert c*t**4-t**3/2<0
assert 0<a and 0<c and 2*c*(a+c)<1
assert z0-(a+c*z0)**2>F(1,50)
# The lower bound for E_D sqrt(LD) increases with z=E_D D,
# since even after discarding 2*c*mu the derivative is positive.
assert 16*c*c*F(1,50)>F(1,24)
assert F(1,54)-F(2,9)*F(2,27)+F(3,2)*F(2,27)**2==F(5,486)
assert 72*v**3-36*v**2-18*v+1>0 and v>F(3,4)
def floorroot(x):
    assert x>=0
    return F(isqrt((x.numerator<<96)//x.denominator),1<<48)
@lru_cache(None)
def xdata(x):
    n=(2+x*x)/6
    return n,floorroot(v+(1-v)*(n+1)/4)
@lru_cache(None)
def udata(u):
    z=max(z0,F(3,8)+F(45,2)*u*u)
    m=a+c*z
    return m,z-m*m
@lru_cache(None)
def yc(y):
    return (151-8*y+y*y)/216
def lower(box):
    (x,X),(y,Y),(u,U)=box
    n,r=xdata(x); N,_=xdata(X)
    V=X*X*(1-y*y)/96
    m,w=udata(u)
    e=m-(floorroot(V*w)+F(1,1<<48)+V)/2
    assert e>=0
    p=e*r
    # F1+(1-n)*p and F2+(1-n)*p. Keep n coupled.
    def affine(k):
        return p+(k-p)*(n if k>=p else N)
    f=F(1,2)-X
    return max(affine(F(3,4))+f*(u if f>=0 else U),affine(yc(Y)))-v*v*(1+V)
def verify(box):
    stack=[(box,0)]
    count=dep=0;worst=F(1)
    while stack:
        b,d=stack.pop()
        g=lower(b)
        if g>0:
            worst=min(g,worst)
            count+=1
            dep=max(dep,d)
            continue
        assert d<65,(d,b,g)
        widths=[(q-p)*w for (p,q),w in zip(b,[2,1,22])]
        i=widths.index(max(widths))
        p,q=b[i];t=(p+q)/2
        for interval in [(p,t),(t,q)]:
            stack.append((b[:i]+(interval,)+b[i+1:],d+1))
    print('leaves',count,'depth',dep,'worst lower bound',worst,flush=True)
if __name__=='__main__':
    print('v',v,'z_min',z0,'mu(z)>=',a,'+',c,'* z',flush=True)
    verify(((F(0),F(2)),(F(0),F(1)),(F(5,486),F(1,6))))
    print('PASS')
