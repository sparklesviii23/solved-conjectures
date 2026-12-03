"""Exact and outward-rounded checks for the eight-contact union optimum."""
from fractions import Fraction as F
from verify_directional import Interval as I


def check():
    w=I(F(2,3)).sqrt()
    r=I(F(8,9)).sqrt()
    x=I(F(1,3)).sqrt()
    a=1/(3-4*w+2*r)
    b=(1-a)/2
    cost=2*a*(1-w)
    # The equality follows from a(3-4w+2r)=1.
    diff=cost-(b+a*(1-r))
    assert diff.lo<=0<=diff.hi
    # Verify the exact cleared identity on its linear coefficient grid.
    for W in range(2):
        for R in range(2):
            D=3-4*W+2*R
            assert 4*(1-W)==(D-1)+2*(1-R)
    # Mixture beta=gamma=p/16, p=4(1-w)/(3-4w+2r).
    for W in range(3):
        for R in range(3):
            D=3-4*W+2*R
            N=4*(1-W)
            assert 4*(D-N)*(1-W)+2*N*(1-R)==N
    weight=4*a*(1-w)
    assert weight.lo>0 and weight.hi<1
    assert r.lo>F(1,2) and w.hi<1
    assert (a/3-b).lo>0 and (b-a*(1-w)).lo>0
    assert (2*b-cost).lo>0
    ymax=a*(1-w+x)/2
    assert (ymax-b).lo>0
    assert (2*b+a*(1-w)-ymax-cost).lo>0
    assert F('.77340106107300')<(1-cost).lo<=(1-cost).hi<F('.77340106107303')
    # Tetrahedral Bloch Gram and centering on a three-vertex face.
    diag=F(1);cross=F(-1,3)
    centre=(diag+2*cross)/3
    assert centre==F(1,9) and diag-centre==F(8,9)
    assert (cross-centre)/(diag-centre)==F(-1,2)
    # Strict compressed-intercept improvement and reassignable traces.
    assert ((7-I(3).sqrt())/6-(1-1/I(2).sqrt())).lo>0
    assert 1+8*F(1)==9 and 1+8*F(1,4)==3
    print('Double tetrahedron exact union visibility',float((1-cost).lo),
          'rho of the exposing tuple',float((a/3).lo))
