from math import comb
from itertools import product
from fractions import Fraction as F
n=0
for N in range(1,151):
 assert sum(comb(N,j)**2 for j in range(N+1))==comb(2*N,N)
 assert comb(2*N,N)*(2*N+1)>=4**N
 n+=2
for A in [{0,1,2,5,6,9,10},{1,4,7,9,10,11},set(range(12))]:
 R=sum(i-1 not in A for i in A)
 for shifts in product(range(-4,5),repeat=4):
  s=0; J=set(A)
  for t in shifts:
   s+=t
   J&={x-s for x in A}
  assert len(J)<=len(A)
  assert sum(i-1 not in J for i in J)<=5*R
  n+=1
print(f"{n} exact binomial and shift-intersection checks")
