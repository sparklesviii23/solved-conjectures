from fractions import Fraction as Q
def add(a,b):
 z=a.copy()
 for i,c in b.items():z[i]=z.get(i,0)+c
 return z
def scale(a,c):return {i:v*c for i,v in a.items()}
def conv(a,b):
 z={}
 for i,c in a.items():
  for j,d in b.items():z[i+j]=z.get(i+j,0)+c*d
 return z
checks=0
for m in range(1,21):
 for b in (Q(3,5),Q(0),Q(-5,12)):
  h=Q(1,2*m)
  Y={-1:1/(1-b),1:1/(1-b),0:-(1+b)/(1-b)}
  old={0:Q(1)}; p=Y
  for _ in range(1,m):old,p=p,add(scale(conv(Y,p),2),scale(old,-1))
  eta=scale(add(p,{0:Q(-1)}),Q(1)/(2*m*m*h*h/(1-b)))
  assert not sum(eta.values())
  assert sum(c*(i*h)**2 for i,c in eta.items())==1
  assert max(abs(i*h) for i in eta)<=Q(1,2)
  checks+=1
 for x in (Q(-1),Q(-1,37),Q(0)):
  nodes=[Q(i+1,m+2) for i in range(m+1)]
  ws=[]
  for i,xi in enumerate(nodes):
   val,der=Q(1),Q(0)
   for j,xj in enumerate(nodes):
    if i!=j:val,der=(x-xj)*val/(xi-xj),(val+(x-xj)*der)/(xi-xj)
   ws.append(der)
  assert all(a*b<0 for a,b in zip(ws,ws[1:]))
  assert sum(ws)==0 and sum(w*v for w,v in zip(ws,nodes))==1
  checks+=1
print(f'{checks} exact endpoint normalization/support and alternating-weight checks')
