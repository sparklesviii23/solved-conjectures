from itertools import product
from fractions import Fraction
for a,b,p,q in product(range(1,21),range(1,21),(1,3,5,7),(1,3,5,7)):
    v,z=a+2*b,b-a
    assert 3*(q+2)*(a+b)+6*p*b==2*(p+q+2)*v+(2*p-q-2)*z
    r=Fraction(2*(p+q+2),3*p*q)
    assert r.numerator%4==0 and r.denominator%2
print('6400 exact two-divisor identities')
