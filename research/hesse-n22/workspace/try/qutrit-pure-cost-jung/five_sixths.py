"""Exact constants for rank-one exclusion via a plane and its normal."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:raise RuntimeError('Assertions required')
scale=10**9
def lo(x):
    assert x>=0
    z=isqrt((scale*scale*x.numerator)//x.denominator)
    out=Q(z,scale)
    assert out*out<=x<(out+Q(1,scale))**2
    return out
def hi(x):return lo(x)+Q(1,scale)
def upper(x):return Q(-(-x*scale//1),scale)
def lower(x):return Q(x*scale//1,scale)
def bounds(v,L,iterations=4,verbose=False):
    a=(1-v)/3
    r0=lo(1-v*v)
    midpoint=(2*r0*r0+r0-1)/(2*r0)
    assert Q(2,3)<=L<1 and 0<a<Q(1,3)
    assert r0*r0>Q(1,4) and midpoint>Q(1,10)
    # The d parameter needed for the two selected columns starts positive.
    # Their opposite endpoint d=9/10 also gives loss at most a per column.
    assert 1-(hi(1-r0)+2*hi(a))**2/(1+r0)>a
    assert hi(1-r0)-lo((1+r0)/10)<2*lo(a)
    purity=Q(1,2)
    for it in range(iterations):
        r=hi(L*L-(1-L)*(2*L-1)*purity)
        if r<r0:
            print('PAIR ONLY',v,L,it)
            return
        assert r<1
        d=upper(1-(lo(1-r)+2*lo(a))**2/(1+r))
        assert a<d<Q(9,10) and L*d>a
        z=hi(d*(1-a))-lo(a*(1-d))
        assert 0<z<1
        n=upper(z*z)
        q=upper((L*d-a)/(1-d+2*lo(a*(1-d))/z))
        assert 0<q<1 and n<r0
        # The eigenvalue fraction of the smaller eigenvalue on the plane
        # perpendicular to the optimizing mean's top eigenvector.
        t=min(Q(1,2),q/(1-L))
        purity=max(purity,lower(t*t+(1-t)**2))
        if verbose:print('step',it+1,'upper r, d, n, q',*(x*scale//1 for x in (r,d,n,q)))
    H=upper(L/(1-q))
    w=lower((r0-n)/(1-n))
    assert Q(2,3)<=H<1 and 2*H-1<w<1
    k=lo((w*w-(2*H-1)**2)/(1-(2*H-1)**2))
    p=lower(k/(1+k))
    assert 0<p<=Q(1,2)
    A=Q(1,2)-lo(H*(1-H))
    loss=max(A,2*p*A*(1-n)+(1-2*p)*n,(1-n)*A)
    assert loss<a
    if verbose:print('H, w, p, A, loss in units 1e-9',*(x*scale//1 for x in (H,w,p,A,upper(loss))))
    print('PASS visibility',v,'norm cap',L,'strict lower slack in units of 1e-9',(a-loss)*scale//1)
V=Q(79313,100000)
profiles=[(Q(5,6),Q(2,3)),(Q(41,50),Q(17,25)),(Q(81,100),Q(7,10)),(Q(4,5),Q(71,100)),(V,Q(143,200))]
if __name__=='__main__':
    assert V>Q(1,2) and (3+6*V)*(6*V-3)**2>24
    for v,L in profiles:
        bounds(v,L,verbose=True)
        e=(v-V)/(1+2*v)
        assert 0<=e<Q(1,2)
        assert (1-2*e)*(1-v)/3+e==(1-V)/3
        print('sufficient good weight',2/L,'mixed eigenvalue fraction',e)
