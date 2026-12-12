"""Rational bridge to a tube around every phased qutrit SIC."""
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Assertions required')
c=F(93969262078,10**11);C=c+F(1,10**11)
assert 8*c**3-6*c<1<8*C**3-6*C
b=F(49,500)
r=F(7,400)
assert b/2+r<F(1,15)
# The sector chord has h-coordinate 4 cos(pi/9)/(9 cos(beta)).
g=1-b*b/2+b**4/24
q=(9-8*C)/27;Q=(9-8*c)/27
h=(3+8*c)/27;H=(3+8*C)/27
z=4*c/(9*g)
assert 0<q<Q<F(1,9) and z>H and F(4,9)*c>H
a=(z-H)/(F(1,9)-q)
assert a>0
assert (F(1,3)-Q)/2>H/3
v=(h+a*(F(1,3)-Q))/(F(1,2)+a/3)
V=(1+4*C)/6
assert v*(1-3*r*r)>V
print('threshold beta',b,'projector tube',r)
print('direct Hesse distance at most',b/2+r)
print('rational lower bound on sector visibility',v)
print('slack in v*(1-3r^2)-t at least',v*(1-3*r*r)-V)
print('PASS')
