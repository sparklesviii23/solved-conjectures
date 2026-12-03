"""A joint trace and mean-anisotropy certificate at v=3/4."""
from fractions import Fraction as F
from math import isqrt
from pairs import int_coeff, root_check

def constants(e,B,C):
    v=F(3,4);r=1-e;z=min(1,v/r)
    assert 0<=e<=F(1,2) and B>=0 and 0<=C<F(1,2)
    assert root_check(int_coeff((B,0,r*(C-F(1,2))-B,r/2)),F(0),z)
    if z<1:assert root_check(int_coeff((B,v*(C-F(1,2)),v/2-B,0)),z,F(1))
    return F(2,9)*(1-2*C)**3

def collision(m):
    g=10**10;k=isqrt(10*g*g);l=F(k,g);h=F(k+1,g)
    assert l*l<=10<=h*h
    if m*h<=1:return (1+m*l)**2/(9*m*(1+h)**2)
    return 4*l/(9*(1+h)**2)

def verify_mixed():
    # Rational region m<=endpoint and trace-weighted mean anisotropy <=cap.
    v=F(3,4)
    B,C=F(77343,1000000),F(15594,1000000)
    factor=constants(F(1,2),B,C)
    rows=[]
    for m,cap in [(F('.19'),F('.44')),(F('.20'),F('.42')),(F('.22'),F('.36')),
                  (F('.25'),F('.28')),(F('.28'),F('.21')),(F('.30'),F('.16')),
                  (F('.32'),F('.12')),(F('.34'),F('.07'))]:
        margin=(2*(1-v)-v*m)/3-B-C+3*B*collision(m)-factor*cap/2
        assert margin>=0,(m,cap,margin)
        rows.append((m,cap,margin))
    print('3/4 cost bands (max m, max mean anisotropy):',[(str(m),str(cap)) for m,cap,_ in rows])
    return rows
