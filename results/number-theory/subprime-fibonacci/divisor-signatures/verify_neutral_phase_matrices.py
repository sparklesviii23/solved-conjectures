from fractions import Fraction as F
from itertools import product
p0=[1,3,5,7,11,13,17,19]
found={(p,q,h) for p,q,h in product(p0,p0,range(1,13))
       if 2**h*(3*p*q-2*p-2*q-4)==(-1)**h*(p+q-4)}
vectors={(5,1,1):(1,3),(1,5,1):(3,1),(7,1,2):(1,5),(1,7,2):(5,1)}
assert found==vectors.keys()
for (p,q,h),v in vectors.items():
 a,b=map(F,v)
 for d in (2,)*h+(p,q):
    if d>2: assert a+b==d and d in (5,7)
    a,b=b,(a+b)/d
 assert (a,b)==v
print('768 eigenvalue equations and the four disallowed fixed vectors passed')
