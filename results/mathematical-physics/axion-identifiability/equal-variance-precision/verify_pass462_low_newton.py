from fractions import Fraction as F
from itertools import combinations
def divided(xs,k):
    ys=[x**k for x in xs]
    for j in range(1,len(xs)):
        ys=[(ys[i+1]-ys[i])/(xs[i+j]-xs[i]) for i in range(len(ys)-1)]
    return ys[0]
times=0
for L in range(1,6):
 for X in combinations([F(i*i,9) for i in range(7)],L):
  for ell in range(1,L+1):
   assert divided(X,ell-1)==int(ell==L)
   times+=1
print(f'{times} rational leading-power checks in squared frequency, including zero')
