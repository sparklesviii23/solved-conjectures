from fractions import Fraction as F
from itertools import product
checks=0
def solve(a,b):
 a=[list(r)+[v] for r,v in zip(a,b)]
 n=len(a)
 for j in range(n):
  i=next(i for i in range(j,n) if a[i][j])
  a[i],a[j]=a[j],a[i]
  v=a[j][j];a[j]=[x/v for x in a[j]]
  for i in range(n):
   if i!=j:
    v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[j])]
 return [row[-1] for row in a]
for p,(a,b),z in product(range(9),[(F(4,5),F(6,5)),(F(7,8),F(9,8))],(F(0),F(1),F(2))):
 mm=[(b**(j+1)-a**(j+1))/((b-a)*(j+1)) for j in range(2*p+1)]
 M=[[mm[i+j] for j in range(p+1)] for i in range(p+1)]
 v=solve(M,[z**i for i in range(p+1)])
 for j in range(p+1):
  assert sum(v[i]*mm[i+j] for i in range(p+1))==z**j
  checks+=1
print(f'Pass506: {checks} exact polynomial-representer identities.')
