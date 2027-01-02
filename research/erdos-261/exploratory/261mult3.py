from itertools import product
def find(D,b,lo,hi):
 M=1<<b
 pairs=[]
 for ds in product(range(D+1),repeat=b-1):
  x=sum(d<<(b-i) for i,d in enumerate(ds,2))
  if lo*x<M or hi*x>=M:continue
  y=sum((i*d)<<(b-i) for i,d in enumerate(ds,2))
  pairs.append((x,y,ds))
 best=[min((e for e in pairs if (h*e[0]+e[1])%M==0),default=()) for h in range(M)]
 return best
if __name__=='__main__':
 for D in (2,3):
  for b in range(3,10):
   M=1<<b
   best=find(D,b,7,3)
   second=find(D,b,4,7/3)
   print(D,b,best.count(()),second.count(()))
   if () not in best+second:break
