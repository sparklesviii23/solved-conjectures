from fractions import Fraction
from itertools import product
for a,b,d in product(range(1,40), range(1,40), (1,3,5,7,11)):
    assert 3*d*b+6*(a+b)==(d+4)*(a+2*b)+(d-2)*(b-a)
rho=lambda d: Fraction(d+4,3*d)
assert rho(1)*rho(5)==1
print('7605 arithmetic checks and exact balanced multiplier passed')
