from fractions import Fraction as F
times=0
for q in range(1,7):
 for m in range(1,8):
  rows=[0]+list(range(q,q+m-1))
  A=[[F(i**p) for i in range(1,m+1)]+[F(p==0)] for p in rows]
  for j in range(m):
   k=next(k for k in range(j,m) if A[k][j])
   A[j],A[k]=A[k],A[j]; v=A[j][j]
   A[j]=[x/v for x in A[j]]
   for k in range(m):
    if k==j: continue
    v=A[k][j]; A[k]=[x-v*y for x,y in zip(A[k],A[j])]
  w=[row[-1] for row in A]
  for p in rows:
   assert sum(w[i-1]*i**p for i in range(1,m+1))==(p==0)
   times+=1
print(f'{times} rational generalized-Vandermonde cancellation checks')
