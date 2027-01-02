"""Directed rational bounds on both coherences in circles.md."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:
    raise RuntimeError("Enable assertions")
scale=10**30
def down(x):
    return Q(isqrt(x.numerator*scale*scale//x.denominator),scale)
def up(x):
    return down(x)+Q(1,scale)

vl=(1+down(Q(5)))/4
vh=(1+up(Q(5)))/4
al=(1-vh)/3
ah=(1-vl)/3
n=2048
for i in range(n):
    r,s=Q(i,2*n),Q(i+1,2*n)
    k=1-s
    z=k-ah*(1+k)
    x=min(al*(1+r),r/2)
    y=min(ah*(1+s),s/2)
    # r-X = max(r/2,r-a*(1+r)), increasing.
    c=max(r/2,r-ah*(1+r))
    assert z>0
    if y==s/2 and s/2<=al*(1+s):
        # X=r/2 on the whole interval. Cancel the vanishing factor r.
        assert Q(3,2)*(1-al)*up(1-r)<vl+down(3*z/4)
    else:
        assert down(3*k*z/4)+down(x*c)>vh*up(1-r),i
    assert down(3*r*c/4)+down((x+al*(1-2*s))*z)>vh*up(s),i
print(n,"intervals passed for both groups including the endpoint limit.")
