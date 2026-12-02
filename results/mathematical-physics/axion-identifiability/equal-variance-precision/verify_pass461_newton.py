from fractions import Fraction as F
from itertools import combinations
def dd(xs,k):
    ys=[x**k for x in xs]
    for j in range(1,len(xs)):
        ys=[(ys[i+1]-ys[i])/(xs[i+j]-xs[i]) for i in range(len(ys)-1)]
    return ys[0]
times=0
for L in range(1,6):
 for X in combinations([F(i,3) for i in range(7)],L):
  for k in range(L):
   assert dd(X,k)==int(k==L-1)
   times+=1
print(f'{times} exact Newton leading-term checks')
