from fractions import Fraction as F
from itertools import product
checks=0
for r in range(1,9):
 nodes=[F(i) for i in range(-r,r+1) if i]
 for z in (F(0),F(1,3),F(-2,3),F(3,2)):
  coeff=[prod for x in nodes for prod in [__import__('math').prod((z-y)/(x-y) for y in nodes if y!=x)]]
  for j in range(2*r):
   assert sum(a*x**j for a,x in zip(coeff,nodes))==z**j
   checks+=1
# Different non-symmetric laws on a common guard, same first M moments:
# alternating binomial weights are a finite difference of order M+1.
from math import comb
for M in range(1,13):
 n=M+1; xs=[F(i,n) for i in range(n+1)]
 for d in range(M+2):
  val=sum((-1)**i*comb(n,i)*x**d for i,x in enumerate(xs))
  assert (val==0)==(d<=M)
  checks+=1
print(f'Pass501: {checks} exact signed-node and unequal-law moment checks.')
