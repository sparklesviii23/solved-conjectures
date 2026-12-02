from fractions import Fraction as F
from itertools import product
from math import comb
checks=0
# Vandermonde recurrence and convolution of finite Taylor coefficients.
def choose(x,j):
 r=F(1)
 for k in range(j):r=r*(x-k)/(k+1)
 return r
for x,y in product((F(-2),F(-1,2),F(1,3),F(0),F(5,2)),repeat=2):
 for j in range(13):
  assert sum(choose(x,k)*choose(y,j-k) for k in range(j+1))==choose(x+y,j)
  checks+=1
# Exact pooling/variation bound on every finite small shift word, including deletion gaps.
for t in product((F(-1,2),F(-1,4),F(0),F(1,4),F(1,2)),repeat=4):
 var=sum(abs(t[j+1]-t[j]) for j in range(3))
 for mask in range(1,16):
  kept=[t[j] for j in range(4) if mask>>j&1]
  assert sum(abs(y-x) for x,y in zip(kept,kept[1:]))<=var
  for s in range(len(kept)+1):
   groups=[kept[:s],kept[s:]]
   ranges=[max(g)-min(g) for g in groups if g]
   assert sum(min(1,d**3) for d in ranges)<=sum(ranges)<=var
   checks+=1
print(f'Pass498: {checks} exact Taylor and ordered variation checks.')
