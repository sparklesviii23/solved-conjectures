"""Directed rational bounds on the split optimum and joint tilt."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:raise RuntimeError('Assertions required')
def enclosure(x):
    a=isqrt((x.numerator<<96)//x.denominator)
    return Q(a,1<<48),Q(a+1,1<<48)
c,C=enclosure(Q(1,3));d,D=enclosure(Q(2,3))
# Plane singular values of the Fourier matrix are sqrt(r2) +- 5/(12 sqrt(3)).
r2=Q(1,20)**2+Q(25,72)
assert r2>Q(25,432)
def split(q):
    # q belongs to [sqrt(2/3)_lo, sqrt(2/3)_hi].
    return 1-Q(25,22)*(1-q)
assert Q(11,14)<split(d)<=split(D)<Q(99,125)
def cubic(t):return 72*t**3-36*t**2-18*t+1
assert cubic(Q(99,125))<0<cubic(Q(4,5))
t=Q(7,8)
# s^2-2tcs+t^2 c^2 with c^2=(1+1/sqrt(3))/2.
upper=Q(5,6)*((1+t*t)/2-(1-t*t)*c/2-t*d)+Q(4,15)*(1-t*t)
v=1-Q(15,11)*upper
assert v>Q(4,5)
print('split ceiling at most',split(D),'below 99/125')
print('joint tilt visibility at least',v,'above 4/5')
print('PASS')
