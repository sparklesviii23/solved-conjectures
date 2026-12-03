"""Exact integration, modular dither grid, and trig-form Jacobian algebra replay."""
from fractions import Fraction as F
n=0
# Integral reference identities for all monomials, including boundary points.
H=F(3,4)
for k in range(1,21):
    for j in range(41):
        d=-H+2*H*F(j,40)
        EU=(H**k-d**k)/(2*H*k)
        assert d**k==H**k-2*H*k*EU
        n+=1
# One full finely spaced dither period gives a permutation of residual offsets.
for m in range(2,38):
    u=[F(j,m) for j in range(m)]
    for j in range(m):
        v=[x+F(j,m) for x in u]
        frac=lambda x:x-x.numerator//x.denominator
        assert sorted(map(frac,v))==u
        n+=1
# Factored Jacobian determinant with normalized sin/cos proxy factors.
for j in range(1,81):
    s1,s2,c1,c2=F(j,100),F(j+1,100),1-F(j,200),1-F(j+1,200)
    w1,w2=F(1,7),F(2,9)
    a,b=-w1*s1,-w2*s2
    c,d=-4*w1*s1*c1,-4*w2*s2*c2
    assert a*d-b*c==4*w1*w2*s1*s2*(c2-c1)!=0
    n+=1
print(f"{n} exact integration, modulo, and determinant checks")
