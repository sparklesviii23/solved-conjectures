from itertools import product
from fractions import Fraction
def cover(D,b,more=False):
 M=1<<b
 pairs=[]
 for ds in product(range(D+1),repeat=b-1):
  x=sum(d<<(b-i) for i,d in enumerate(ds,2))
  if x>=M//2 or not x:continue
  y=sum((i*d)<<(b-i) for i,d in enumerate(ds,2))
  pairs.append((x,y,ds))
 pairs=sorted(pairs)
 bad=[]
 candidates=[]
 for h in range(M):
  best=[e for e in pairs if (h*e[0]+e[1])%M==0]
  best.sort()
  start=max([e for e in best if 3*e[0]<M],default=None)
  end=min([e for e in best if 4*e[0]>=M],default=None)
  if not start or not end:
   bad.append((h,start,end))
  elif 3*end[0]>=M+2*start[0]:
   bad.append((h,start,end))
  else:candidates.append((h,start,end))
 if more:print(bad)
 return bad,candidates
for D in (2,3):
 for b in range(3,10):
  bad,c=cover(D,b)
  print(D,b,len(bad),[h for h,a,x in bad][:10])
  if not bad:break
