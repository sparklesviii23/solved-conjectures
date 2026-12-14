"""Exact scalar cutoffs for the flag leakage bounds."""
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Assertions required')
V=Q('.79845220447136') # below the established reducible visibility
v=Q('.79313');alpha=(1-v)/3
assert 72*v**3-36*v**2-18*v+1>0 and Q(3,4)<v<V
assert ((V-v)/(6*V*v))**2>Q('.00000196')
assert Q('.81649')**2<Q(2,3)<Q('.81650')**2
b=(1-Q('.81649'))/2
f=max(b-alpha,(1-b-alpha)**2/(4*(1-b)))
R=3*f/alpha
assert R<Q('8.436')
leak=Q('.00013169')
assert 2*leak*R<(V-v)/(3*V)
print('direct POVM limit',Q('.00000196'),'contact limit',leak,'price bound',R)
l=Q('.333137')
h=Q(1,3)-l
g=Q('.12')
assert Q(1,18)+Q('.100582')-l*l < (Q(1,3)-g)**2
assert 0<9*h<3*g
assert 2*h/(3-9*h/g)<leak
print('condition with spread bound, lambda >=',l,'worst leakage <=',2*h/(3-9*h/g))
assert 2*h/(3-9*h/g)<Q('.00013155')
print('PASS')
