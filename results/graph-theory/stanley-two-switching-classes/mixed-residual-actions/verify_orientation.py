from fractions import Fraction as Q
from itertools import product, permutations

def rank(data):
 a=[list(map(Q,r)) for r in data]; k=0
 for i in range(len(a[0])):
  j=next((j for j in range(k,len(a)) if a[j][i]),None)
  if j is None:continue
  a[k],a[j]=a[j],a[k]
  for j in range(k+1,len(a)):
   x=a[j][i]/a[k][i]
   if x:a[j]=[r-x*s for r,s in zip(a[j],a[k])]
  k+=1
  if k==len(a):break
 return k

indices=list(product((0,1),range(3),range(3)))
rows=[]
for side in (0,1):
 for v in range(3):
  rows.append([int(h==side and i==v) for h,i,j in indices])
  rows.append([int(h==side and j==v) for h,i,j in indices])
for x,y in product(range(3),repeat=2):
 rows.append([int((h==0 and i==x and j!=y) or (h==1 and j==y and i!=x)) for h,i,j in indices])
before=rank(rows)
assert before==14
for x,y in product(range(3),repeat=2):
 assert rank(rows+[[int(i==x and j==y) for h,i,j in indices]])==before
for f in permutations(range(3)):
 inv=tuple(f.index(i) for i in range(3))
 for i,j in product(range(3),repeat=2):
  p=list(range(3)); z=inv[j];p[i],p[z]=p[z],p[i]
  sig=tuple(f[p[k]] for k in range(3));rev=tuple(sig.index(k) for k in range(3))
  assert sig[i]==j and rev[j]==i
  assert all((b==f[a])==(sig[a]==f[rev[b]]) for a,b in product(range(3),repeat=2))
assert (6**2)>2**4
print("Orientation equations imply sign negation; 54 exact matching swaps passed")
