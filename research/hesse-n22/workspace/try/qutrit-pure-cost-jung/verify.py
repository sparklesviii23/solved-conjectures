"""Rational endpoint bounds for the pure-cost projection lemma."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:raise RuntimeError('Assertions required')
scale=10**10
def lo(x):
    assert x>=0
    z=isqrt((scale*scale*x.numerator)//x.denominator)
    out=Q(z,scale)
    assert out*out<=x<(out+Q(1,scale))**2
    return out
def hi(x):return lo(x)+Q(1,scale)
def check(v,L,n):
    alpha=(1-v)/3
    r0=lo(1-v*v);r1=Q(3,4)
    assert Q(1,2)<L<1 and r1**2>L*L+(1-L)**2
    assert 0<alpha<Q(1,3)
    # The midpoint direction has squared overlap at least this much
    # with every cost, so the zero of the signed amplitude can be reached.
    assert 2*r0/(1+r0)+(2*r0*r0+r0-1)/(2*r0)>1
    assert 1-(hi(1-r0)+2*hi(alpha))**2/(1+r0)>alpha
    best=Q(1);proj=Q(1)
    for j in range(n):
        r=r0+(r1-r0)*j/n
        R=r0+(r1-r0)*(j+1)/n
        d=1-(lo(1-R)+2*lo(alpha))**2/(1+R)
        assert alpha<d<1
        z=hi(d*(1-alpha))-lo(alpha*(1-d))
        assert 0<z<1 and L*d>alpha
        q=(L*d-alpha)/(1-d+2*lo(alpha*(1-d))/z)
        assert 0<q<1 and r>z*z
        h=(r-z*z)/(1-z*z)
        assert 1>h*h>Q(1,3)
        proj=min(proj,h*h-Q(1,3))
        b=(1-q)*(1+lo((4*h*h-1)/3))/2
        assert b>L
        best=min(best,b-L)
    print('PASS visibility',v,'norm cap',L,'intervals',n)
    print('strict lower slack in units of 1e-8',
          'projected overlap',proj*10**8//1,
          'eigenvalue',best*10**8//1)
if __name__=='__main__':
    check(Q(4,5),Q(167,250),300)
    V=Q(79313,100000)
    assert V<Q(4,5) and (3+6*V)*(6*V-3)**2>24
    eps=(Q(4,5)-V)/(1+Q(8,5))
    assert eps==Q(687,260000)
    assert (1-2*eps)/15+eps==(1-V)/3
    print('mixed eigenvalue fraction',eps,'visibility',V)
    print('sufficient good weight',2/Q(167,250))
