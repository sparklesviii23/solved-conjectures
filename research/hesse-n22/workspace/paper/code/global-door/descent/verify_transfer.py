"""Exact elementary enclosures for the conditional flagged lift."""
from fractions import Fraction as F
from math import isqrt

def bounds_sqrt(x,scale=10**15):
    z=isqrt((x.numerator*scale**2)//x.denominator)
    return F(z,scale),F(z+1,scale)

def verify():
    # L=1+2 t3 is the largest root here, from the triple angle identity.
    cubic=lambda l:9*l**3-36*l**2+36*l-8
    l,h=F('2.58625682771454'),F('2.58625682771455')
    assert cubic(l)<0<cubic(h) and l>2+F(1,2)
    s,S=bounds_sqrt(3*l)[0],bounds_sqrt(3*h)[1]
    a=(s-bounds_sqrt((9-s*s)/2)[1])/3
    A=(S-bounds_sqrt((9-S*S)/2)[0])/3
    # (s-a)/(3-a) increases in s and decreases in a on s<=3.
    u,U=(s-A)/(3-A),(S-a)/(3-a)
    assert 0<u<=U<1
    assert F('0.76615450')<(4*u*u-1)/3<=(4*U*U-1)/3<F('0.76615453')
    assert l/3>F('0.862')
    assert 3*((h-1)/2)**2<2
    print("Common-offset flagged lift >0.76615450; 3+1 isotropic test >0.862.")

if __name__=='__main__':
    verify()
