"""Rational comparisons for one pure cost and one other contact."""
from fractions import Fraction as Q
if not __debug__:raise ValueError("assertions required")
v=Q(79313,100000)
alpha=(1-v)/3
h=1-alpha*(3-4*alpha)
z=4*alpha**2*2*(1-alpha)*(1-2*alpha)
# xi = h - sqrt(z)
lo,hi=Q(637414,10**6),Q(637415,10**6)
assert h>hi and (h-hi)**2<z<(h-lo)**2
assert 3-1/hi<Q(14312,10000)
assert 3/hi>Q(47,10)
assert hi<Q(638,1000)
print('xi strictly between',lo,hi)
print('pure effect trace strictly below',Q(14312,10000))
print('ordinary u sum strictly above',Q(47,10))
print('PASS')
