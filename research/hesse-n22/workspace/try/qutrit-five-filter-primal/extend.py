"""Rational comparisons for five-outcome deletion at the Hesse target."""
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Assertions required')
W=Q(397,500)
V=Q(79313,100000)
assert (3+6*V)*(6*V-3)**2>24 and V>Q(1,2)
d=(W-V)/(3*W)
M=Q(625,579)
assert 1-1/M==Q('.0736') and d>0 and (M+1)**2*(1-d)**2<=4*M*(1+d)**2
print("W",W,"V",V,"leakage limit",d,"condition number",M,"deletion",1-1/M)
print("PASS")
