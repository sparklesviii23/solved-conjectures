from fractions import Fraction as F
from itertools import product
from math import comb
checks=0
# Two signed perturbation measures annihilating the first 2p moments.
# Their effect on the product of two p-degree coefficient vectors vanishes exactly.
for p in range(1,11):
 d=2*p+1; xs=[F(j,d) for j in range(d+1)]
 ws=[F((-1)**j*comb(d,j),2**d) for j in range(d+1)]
 for k,l in product(range(p+1),repeat=2):
  assert sum(w*x**(k+l) for x,w in zip(xs,ws))==0
  checks+=1
 assert sum(w*x**d for x,w in zip(xs,ws))!=0
# Coefficient l1 controls the effect of bounded coordinatewise moment errors.
for p in range(1,15):
 a=[F((-1)**j,j+1) for j in range(p+1)]
 b=[F(1,j+1) for j in range(p+1)]
 c=[sum(a[j]*b[i-j] for j in range(p+1) if 0<=i-j<=p) for i in range(2*p+1)]
 eps=F(1,101)
 for s in (-1,1):
  d=[eps*(-1)**(j+s) for j in range(2*p+1)]
  assert abs(sum(u*v for u,v in zip(c,d)))<=eps*sum(map(abs,a))*sum(map(abs,b))
  checks+=1
print(f'Pass507: {checks} exact polynomial-product and moment transfer checks.')
