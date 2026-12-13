"""Final scalar comparison. The parameter d is chordal distance in the nine projectors."""
from fractions import Fraction as F
assert __debug__
radius=F(1,350)
gain=F(1,2000)
c=F(192,10000)
z=F(1001,1000)
eta=F(11,10)
kappa=F(7,80)
D=F(6001,1000)
assert c*c<2*(1-radius**2)/5400
assert z*z*(1-radius**2)>1
assert F(3,5)*(2*z*z+z**4*radius**2)<eta**2
assert 6/(1-radius**2)<D
assert F(3,5)*F(4,5)*z*z+z*radius/5<F(49,100)
assert 2/(1-radius**2)<F(2001,1000)
L=F(7,5)*z+c/kappa
H=F(49,100)+eta*L+L*L*D/4
m=c-F(2001,1000)*gain-H*radius
assert m>F(4,10000)
print("distance radius",radius,"gain per unit distance",gain)
print("upper quadratic factor",H)
print("remaining linear margin",m)
print("PASS")
