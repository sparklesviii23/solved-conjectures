from fractions import Fraction as F
from itertools import product
for a,b,h in product(range(1,8),range(8),range(1,8)):
    c=F(a,a+h)
    g=1-c
    assert a*a/c+b*b/g==(a+b)**2+F(a*(h-b)**2,h)
print('392 exact allocation-regret identities')
