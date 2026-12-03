"""Uniform small-excess theorem for the all-distinct ternary STAR assignment."""
from fractions import Fraction as F
from itertools import product
from pairs import polynomials
from rows import root_upper


def quadratic_min(a,b,c,lo,hi):
    pts=[lo,hi]
    if c>0 and lo < -b/(2*c) < hi:
        pts.append(-b/(2*c))
    return min(a+t*(b+c*t) for t in pts)


def two_terms(poly,other,P,X):
    vals=[]
    for wi,wj in product(P,repeat=2):
        a,b,c,d=[wj*l+wi*r for l,r in zip(poly,other)]
        assert d==0
        vals.append(quadratic_min(a,b,c,*X))
    return min(vals)


def surplus(v,excess):
    w,same,bx,by,U,V=polynomials(v)
    dc=F(4,3)*root_upper(excess)
    assert dc<F(1,3)
    P=((F(1,3)-dc)/3,(F(1,3)+dc)/3)
    dx=root_upper(excess/2)/(F(1,3)-dc)
    X=(max(0,F(1,4)-dx),min(1,F(1,4)+dx))
    C=two_terms(U,V,P,X)
    D=two_terms(by,[-b for b in bx],P,X)
    return w-v+D+3*quadratic_min(C,-C,v*same,*P)


def verify():
    for v in map(F,('0.715','0.725','0.735')):
        lo,hi=0,10**9
        while hi-lo>1:
            mid=(lo+hi)//2
            if surplus(v,F(mid,10**12))>0:
                lo=mid
            else:
                hi=mid
        E=F(lo,10**12)
        assert E>0 and surplus(v,E)>0
        print('All minimum traces at',v,'pass for E <=',E,flush=True)
