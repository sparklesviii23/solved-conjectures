"""Exact scalar checks for the fixed four-ray visibility limit proved in Result.md."""
from fractions import Fraction as Q
from math import isqrt
import sys

if not __debug__:
    raise RuntimeError('Assertions required')
mode = sys.argv[1] if len(sys.argv)>1 else ''
assert mode in ('','score','overlap')
flag_penalty, plane_penalty = Q(3,10), Q(7,10)
if mode=='score':
    flag_penalty = Q(1,10)
cap = Q(1,3)
# Basis scores with zero and at least two flag labels.
assert 2-flag_penalty-2*plane_penalty <= cap
assert 1-plane_penalty <= cap
# Exactly one flag, T<=4/3; the linear upper bound is increasing.
def offset(T):
    return -flag_penalty*(2-T)-plane_penalty*T
assert offset(Q(4,3))+Q(4,3) <= cap
# Coincident trine labels: use 2-T, a decreasing affine total score.
assert offset(1)+1 <= cap and offset(2) <= cap
# For T=1+t>=4/3, the upper bound is -1/2 -9t/10 + sqrt(3t).
a = cap-offset(1)-Q(1,2)
d = plane_penalty-flag_penalty+Q(1,2)
assert a>0 and d>0 and 4*a*d==3
# (a+d*t)^2-3*t=(a-d*t)^2.
sharp = 2*(1-plane_penalty)
white = -2*(flag_penalty+2*plane_penalty)/3
b = (cap-white)/(sharp-white)
assert b==Q(11,13)

# For the explicit complement-frame example, the common-b white-budget
# formula is attained for the smallest trace. Bound its value from ABOVE.
l,h,c = Q(29,50),Q(31,50),Q(3,5)
weights = (l,h,h,l,c)
u = l/(2*(1-h))
if mode=='overlap': u += Q(1,1000)
assert 0<u<1 and sum(weights)==3
assert (1-l)+2*(1-h)*u==1
assert 2*(1-h)*(1-u)+(1-l)+(1-c)==1
S=10**14
def roots(x):
    k=isqrt(x.numerator*S*S//x.denominator)
    low,high=Q(k,S), Q(k+1,S)
    assert low**2 <= x <= high**2
    return low,high
rmin,rmax=roots(1-h)
Rmin,Rmax=roots(1-l)
_,midmax=roots(1-c)
lambda_lo=1/(2+2*rmax+2*Rmax+midmax)
gh_lo=1/rmax-1
gl_hi=1/Rmin-1
extra=(1+2*b)*gh_lo-(1-b)*gl_hi
assert extra>0
best=b/(1+lambda_lo*(1-l)*extra)
assert best<Q(74914,100000)<Q(3,4)
print('EXACT flagged-trine ceiling',b,'; fixed common-visibility construction on exhibited frame < 74914/100000')
