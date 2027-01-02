exec(open('261interval.py').read().split('for D in (2,3)')[0])
def cands(b,D):
 M=1<<b
 pairs=[]
 for ds in product(range(D+1),repeat=b-1):
  x=sum(d<<(b-i) for i,d in enumerate(ds,2))
  if x>=M//2 or not x:continue
  y=sum((i*d)<<(b-i) for i,d in enumerate(ds,2))
  pairs.append((x,y,ds))
 best=[[(x,y,ds) for x,y,ds in pairs if (h*x+y)%M==0] for h in range(M)]
 return best
def analyze(b,D,printall=False):
 M=1<<b
 cand=cands(b,D)
 co=[]
 for h,hs in enumerate(cand):
  best=1000000000
  arg=None
  for x,y,ds in hs:
   if M<=3*x:continue
   for u,v,dt in hs:
    if 4*u<M or M+2*x<=3*u:continue
    cost=max(0,(3*y-2*M)/(M-3*x),(6*M-4*M+3*v-2*y)/(M+2*x-3*u))
    # need 3( B-A2 ) >=2(B-A1) iff B>=3A2-2A1
    cost=max(0,(3*y-2*M)/(M-3*x),(3*v-2*y-2*M)/(M+2*x-3*u))
    if cost<best: best=cost;arg=(x,y,ds),(u,v,dt)
  if arg is None:
   if printall:print('bad',h)
  else:co.append((best,h,arg))
 print(b,D,len(cand)-len(co),max(co))
 if len(co)<len(cand):return
 bad=[]
 for n in range(2,int(max(co)[0])+20):
  t=0
  while 4<<t<=n+t+3:t+=1
  H=n+t; R=H+2-(2<<t)
  if R<1<<t:continue
  if not any(0<=R-(x*H+y)//M<1<<t for x,y,_ in cand[H%M]):bad.append((n,t,H,R))
 print('bad n',bad)
analyze(8,3)
analyze(9,3)
analyze(10,2)
analyze(11,2)
