"""Exact constants for perturbation and phase rounding, independent of plane.py."""
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Assertions required')
d=F(1,10**9)
e=F(101,100)
assert (1/e-F(1,2))**2<=F(1,4)-d
assert (F(3,4)-8*d)*28**2>24**2
assert F(28**2,2)+72<22**2
assert 2*(28+8*e)<74 and 4*(22+8)==120 and 2*(22+8*e)<61
assert 4*e+2*e**2*d<5 and 4+5*d<5
assert 9*5+2*74==193 and 9*25+2*74+4*120==853
assert F(853,2)<=427 and 3+28*d<F('3.01')
r=F('3.01')
u=2*r*(F('.151')*193+F('.027')*427)
z=64*5*(F('.064')+F('.019')+5*F('.036'))
b=F('.2')*74**2*d+F('.2')*r*28+F('.038')*120**2*d+F('.144')*61**2*d
assert u+2*(z+b)<450
print('conditional sum coefficient below 450')
assert 2*e<F('2.1') and 3*F('2.1')==F('6.3')
assert F('.06')+F('.8')*F('.07')<F('.12')
assert 6*F('.12')**2<F('.3')**2
assert sum([106,151,27,149,64,19,36])<560
assert F('1.25')**2>F(3,2) and F('1.42')**2>2
move=2*F('1.25')*F('.3')*F('6.3')+F('1.25')**2*F('.56')*F('2.1')
proj=2*F('.8')*F('1.42')*F('6.3')+F(9,2)*F('2.1')/7500
assert move+proj<21
print('one marked triple coefficient below 21')
M=56*21+450
assert M==1626
assert 2*M*7500*d < (2*(F('.08')-9*d))**2
assert 72*e**2<9**2
gap=F('.08')
assert (3+2*28*d+gap)*gap+(3+28*d)*28*d<F(1,4)
assert 1-gap/3>F('.98')**2 and 1/F('1.98')<F('.51')
assert (1/(3-28*d)+F('.51')**2/3)*gap**2<F(9,2500)
print('rounded Gram error below 2/25 and aligned squared distance below 9/2500')
# Consequence for frame variance nu.
nu=F(1,10**20)
assert F(1,9)-F(4,3)*F(1,10**10)>F(1,10)
assert 100*nu==d**2
print('PASS')
