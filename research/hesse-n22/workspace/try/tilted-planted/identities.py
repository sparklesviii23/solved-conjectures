"""Coefficient checks by interpolation for the operator and tangent reductions."""
from fractions import Fraction as F
from itertools import product
def check():
    # Determinant of the shifted compression. h is the required two-column cost.
    for a,b,l,h,re,im in product(range(3),repeat=6):
        det=(a+l-h)*(b-h)-re**2-im**2
        tr=a+b-l
        assert 4*det==(tr-2*(h-l))**2-((a-b+l)**2+4*(re**2+im**2))
    # The spectral sandwich evaluated at the contact gives the second moment.
    for g,k,b in product(range(3),repeat=3):
        assert (g-b)*(k+b)+b*b==g*k+(g-k)*b
    # Two-ray generalized characteristic polynomial has the indicated spread.
    for a,b,x in product(range(3),repeat=3):
        assert (a-b)**2+4*a*b*(1-x)==(1-x)*(a+b)**2+x*(a-b)**2
    # Tangency and exact unrestricted cost match after using the quadratic.
    for p,q,c in product(map(F,range(3)),repeat=3):
        assert 2*(p*c-q)**2-(1-c*c)==(1+2*p*p)*c*c-4*p*q*c+2*q*q-1
        den=(1+2*p*p)*c-2*p*q
        assert 2*c*p*p-(den-c)==2*p*q
    # Jensen's convex summand (m s+mu+nu f(s))_+^2/s is a perspective of x_+^2.
    # At a positive affine piece, its second derivative times s^3 is 2B^2.
    for a,b,s in product(map(F,range(3)),repeat=3):
        assert 2*(a*a*s*s-2*a*s*(a*s+b)+(a*s+b)**2)==2*b*b
    # The qubit comparison is minimized at equal traces for a fixed angle.
    for a,b,y in product(map(F,range(3)),repeat=3):
        assert 2*(a*a+b*b-2*a*b*y)-(1-y)*(a+b)**2==(1+y)*(a-b)**2
    # A zero barycenter with at most four weighted Bloch vectors has a pair
    # with dot <= -1/3, since sum p_i^2 >= 1/4.
    assert (1+F(1,3))*F(1,4)-F(1,3)==0
