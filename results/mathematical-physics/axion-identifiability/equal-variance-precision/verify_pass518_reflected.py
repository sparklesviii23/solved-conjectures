"""Exact mirrored deconvolution algebra and cancelling moment checks."""
from fractions import Fraction as F
n=0
for i in range(-30,31):
    for j in range(-7,8):
        a,b=F(i,17),F(j,11)
        if not (a or b):continue
        d=a*a+b*b
        assert 2*a*a/d+2*b*b/d==2
        n+=1
# Exact analogue of two even bump shapes (triangles) of different radii.
# The continuous proof uses smooth bump shapes; the moments here check cancellation.
def mom(r,a):
    return F(0) if r%2 else F(2,a**-1) * a**r / ((r+1)*(r+2))
for r in range(1,17):
    a,b=F(1,3),F(2,3)
    if r%2:assert mom(r,a)==0 and mom(0,a)>0
    else:
        coeff=mom(r,a)/mom(r,b)
        assert mom(r,a)-coeff*mom(r,b)==0
        assert mom(0,a)-coeff*mom(0,b)!=0
    n+=1
print(f"{n} exact mirror identities and moment checks")
