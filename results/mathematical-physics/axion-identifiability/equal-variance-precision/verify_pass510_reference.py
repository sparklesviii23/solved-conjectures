"""Finite exact algebra replay for spatial localization and the two-score alias."""
from fractions import Fraction as Q
from math import comb
n=0
for j in range(90):
    assert sum(Q(comb(j,l),2**j) for l in range(j+1))==1
    n+=1
# Exact affine inversion and determinant on symbolic rational cosine proxies.
for i in range(2,80):
    c1=1-Q(i,1000);c2=2*c1*c1-1
    a,b=c1-1,c2-1
    c,d=2*(c1*c1-1),2*(c2*c2-1)
    det=a*d-b*c
    assert det==2*(c1-1)*(c2-1)*(c2-c1) and det
    for p,q in [(Q(1,7),Q(1,5)),(Q(2,9),Q(1,11))]:
        E,S=a*p+b*q,c*p+d*q
        assert ((d*E-b*S)/det,(a*S-c*E)/det)==(p,q)
        n+=1
# Fixed central mass along a rational parametrization A, D.
for j in range(1,90):
    r=Q(j,100); C=Q(5,2)
    A=C/(2+r*r);D=2*A*r
    assert C==2*A+D*D/(4*A)
    n+=1
print(f"{n} exact binomial, determinant, and fixed-center checks")
