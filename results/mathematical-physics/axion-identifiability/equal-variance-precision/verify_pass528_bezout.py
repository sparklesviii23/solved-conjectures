from math import comb
from fractions import Fraction as F
def solve(A,b):
 n=len(b); A=[list(map(F,row))+[F(x)] for row,x in zip(A,b)]
 for i in range(n):
  k=next(k for k in range(i,n) if A[k][i])
  A[i],A[k]=A[k],A[i]
  d=A[i][i]; A[i]=[x/d for x in A[i]]
  for k in range(n):
   if k==i:continue
   d=A[k][i]
   A[k]=[x-d*y for x,y in zip(A[k],A[i])]
 return [row[-1] for row in A]
count=0
for L in range(1,16):
 for tau in [F(1,7),F(1,2),F(4,5),F(99,100)]:
  neg={-j:F(comb(L,j))*(-tau)**j for j in range(L+1)}
  M=[[(neg.get(r-j,0)+neg.get(-r-j,0))/2 for j in range(L+1)] for r in range(L+1)]
  p=solve(M,[1]+[0]*L)
  for r in range(-L,L+1):
   assert sum(pw*(neg.get(r-j,0)+neg.get(-r-j,0))/2 for j,pw in enumerate(p))==int(r==0)
   count+=1
  assert sum(p)*(1-tau)**L==1
  count+=1
for B in [F(1,3),F(9,8)]:
 for u in [F(1,9),F(1,27)]:
  for a in [F(1,7),F(1,101)]:
   assert (B+a*u)**2-(B-a*u)**2==4*B*a*u
   count+=1
print(f"{count} exact symmetric Laurent and quadratic identities")
