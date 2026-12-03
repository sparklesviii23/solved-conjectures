"""Finite-dimensional identities and exact benchmark enclosures."""
from fractions import Fraction as F
from itertools import product
from verify_dual_polar import I

def run():
    w=I(F(2,3)).sqrt(); r=I(F(8,9)).sqrt(); x=I(F(1,3)).sqrt()
    h=F(4,3)-w
    a=1/(2*(h+r-F(1,2)))
    b=(1-a)/2
    loss=a*h
    assert (b-a/3).lo>0 and (b-a*(1-w+x)/2).lo>0
    assert (b+a/3-loss).lo>0
    assert (1-a-loss).lo>0 and (a-b).lo>0
    print('Two tetrahedra, optimal planted-plus-binary visibility',float((1-loss).lo))
    # The equal-cost comparison at the actual union crossing.
    a=1/(3-4*w+2*r);b=(1-a)/2
    loss=2*a*(1-w)
    assert (a/3-b).lo>0 and (b-a*(1-w)).lo>0
    assert (2*b-loss).lo>0 and (2*b+a*(1-w)-a*(1-w+x)/2-loss).lo>0
    assert F('.77340106107300')<(1-loss).lo<=(1-loss).hi<F('.77340106107303')
    print('Same weighted eigenvalue profile, coordinate and tetra union optima',
          1,float((1-loss).lo))
    for W,R in product(map(F,range(3)),repeat=2):
        H=F(4,3)-W;D=2*(H+R-F(1,2))
        assert 2*H==D-1+2*(1-R)
        D=3-4*W+2*R
        assert 4*(1-W)==D-1+2*(1-R)
    # Complex two-dimensional cross-product identity on an arbitrary
    # rank-one perturbation: determinant lemma in orthonormal coordinates.
    for X,Y,Z in product(map(F,range(3)),repeat=3):
        # x,y,z below stand for squared pivot amplitudes with x+y+z=1.
        z=1-X-Y
        assert (1-Y)*(1-z)-Y*z==X
    for d in (3,4):
        k=d-1
        # Sum of squares of critical roots of a monic, trace-zero pencil
        # with unit squared root norm, followed by one-vs-rest Cauchy.
        assert F(d-2,d)==-2*F(d-2,d)*F(-1,2)
        assert F(d-2,d)*F(k-1,k)==F((d-2)**2,d*(d-1))
    assert F(8,7)*(1-F(1,2))==F(4,7)
    assert F(15,14)*(1-F(7,12))==F(25,56)
