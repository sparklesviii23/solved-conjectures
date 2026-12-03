from fractions import Fraction as F
from math import prod
checks=0
# Polynomial x^(n+1): exact interpolation error equals the monic node product.
for n in range(1,14):
 nodes=[F(i-n,3) for i in range(n+1)]
 for z in (F(0),F(1,7),F(7,3),F(-7,6),F(20,7)):
  p=sum(x**(n+1)*prod((z-y)/(x-y) for y in nodes if y!=x) for x in nodes)
  assert z**(n+1)-p==prod(z-x for x in nodes)
  checks+=1
# Exact geometric order arithmetic used for the zero-set measure selection.
for k in range(2,100):
 m=F(1,4*k*(k+1))
 assert (k+1)*m==F(1,4*k)
 assert F(2*k+4,k)<=4
 checks+=1
print(f'Pass505: {checks} exact direct-interpolation and shifted-grid checks.')
