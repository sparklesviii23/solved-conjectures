"""Arithmetic checks for the six-label, arbitrary-isotropic-trace theorem."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import shape

def polynomial(m,r,config):
    K=config.K;s=9*config.q; C=(s-3)**2/4;B=C-F(9,4)
    upper=m+F(1,16)-F(9,16)*r-(m+F(1,12)-F(3,4)*r)**2/(F(1,3)-r)
    return s/3-F(2,9)*B*B+2*B*m+(20*s+(F(K,3)-1)*F(9,2))*m*m-K*upper

def scalars():
    # A degree-four polynomial in each variable is determined on this grid.
    for a,b,c in product(range(5),repeat=3):
        x,y,z=a+b+c,a+b,a
        k=x+y+z; m=x*y+x*z+y*z
        lhs=k**4-3*k*k*m-4*m*m+12*k*x*y*z
        rhs=(6*a*b*b*c+5*a*a*b*c+5*a*a*c*c+c**4+5*b*b*c*c
             +5*b*c**3+14*a*b*c*c+6*a*c**3+4*a*b**3+5*a*a*b*b)
        assert lhs==rhs
    for config,n in shape.cases:
        r=F(1,n)
        c=polynomial(F(0),r,config)
        a=(polynomial(F(1),r,config)+polynomial(F(-1),r,config))/2-c
        b=polynomial(F(1),r,config)-a-c
        assert a>0 and 4*a*c>b*b
    r=F(1,9)
    pivot=F(9,100)
    p0=polynomial(pivot,r,shape.sharp)
    slope=(polynomial(pivot+1,r,shape.sharp)-polynomial(pivot-1,r,shape.sharp))/2
    curvature=polynomial(pivot+1,r,shape.sharp)+polynomial(pivot-1,r,shape.sharp)-2*p0
    assert min(p0,slope,curvature)>0
    cosine_bound=(6*((3*shape.sharp.q-1)/2)-1)/4
    assert cosine_bound>F(1,2) and 8*cosine_bound**3-6*cosine_bound-1>0
def gates(config):
    assert config.high**2 > 3+6*config.q
    # Bound the eigenvalue product and Phi slope by interval subdivision.
    start=isqrt(9*config.q.numerator*10**6//config.q.denominator)
    assert F(start,1000)**2 <= 9*config.q
    assert (1000*config.low).denominator==1
    for j in range(start,int(config.low*1000)):
        l,h=F(j,1000),F(j+1,1000)
        Q=3-l*l/3
        z=isqrt((Q**3/54).numerator*10**20//(Q**3/54).denominator)+1
        g=(h/3)**3-l*(3-h*h/3)/6+F(z,10**10)
        H=(l*l-3)/2
        assert 0<g<=1 and l*H>g and h<3
        assert (l*l+9*config.q-6)*l>8
        assert 9*h**2*((h*h+9*config.q-6)*h*g-4*g*g) < 4*((9-h*h)/6)*(l*H-g)**2*config.K
if __name__=='__main__':
    scalars()
    for config,n in shape.cases:
        gates(config)
        print('q',config.q,'failure-polynomial positive; shape coverage',shape.verify(config))
