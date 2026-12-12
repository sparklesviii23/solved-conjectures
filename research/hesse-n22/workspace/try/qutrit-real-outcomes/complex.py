"""Rational comparisons for the complex consequences."""
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Assertions required')
W=Q(4,5);V=Q(79313,100000);B=Q(763,1000)
t=3+6*V
assert t>6 and t*(t-6)**2>24
def alpha(v):return (1-v)/3
contact=Q(3,40)
assert W*contact**2/2<alpha(V)-alpha(W)
print('per-ray distance to conjugate',contact,'contact slack',alpha(V)-alpha(W)-W*contact**2/2)
print('allowed weighted mean squared distance',2*(W-V)/(3*W))
p=Q(9,10)
d=V-p*W
g=(p*W+(1-p)*B-V)/3
eps=Q(11,1000)
assert min(d,g)>0 and d*g>V**2*eps**2
assert d+3*g==(1-p)*B
assert (1-p)*alpha(B)+g+p*alpha(W)==alpha(V)
print('positive numerator',d,g,'imaginary radius',eps,'slack',d*g-V**2*eps**2)
print('PASS',V)
