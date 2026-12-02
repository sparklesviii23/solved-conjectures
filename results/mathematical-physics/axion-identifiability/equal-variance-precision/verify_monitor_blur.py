from fractions import Fraction as Q
def conv(a,b):
 z={}
 for u,p in a.items():
  for v,q in b.items(): z[u+v]=z.get(u+v,0)+p*q
 return z
def variance(a):
 return sum(p*z*z for z,p in a.items())-sum(p*z for z,p in a.items())**2
f={Q(-1,4):Q(1,2),Q(1,4):Q(1,2)}
e={Q(-1,8):Q(1,2),Q(1,8):Q(1,2)}
checks=0
for k in range(2,19):
 s0=Q(k,20)
 for h in range(-5,6):
  s=s0+Q(h,1000)
  for c in (0,1):
   d=(s0-c)/(s-c)
   g={d*x:p for x,p in f.items()}
   old,new=conv(g,e),conv(f,e)
   assert conv(f,old)==conv(g,new)
   assert variance(old)-variance(new)==(d*d-1)*variance(f)
   assert (s-c)**2*variance(g)==(s0-c)**2*variance(f)
   checks+=1
  for u,v in [(Q(1,16),Q(3,16)),(Q(1,7),Q(1,7))]:
   q,r=u*s*s,v*(1-s)**2;blur=Q(11,10)
   assert q/(s*s)-r/(1-s)**2==(u+blur)-(v+blur)
   t=s+Q(1,1000)
   assert q/(t*t)-r/(1-t)**2<u-v
   checks+=1
print(f'{checks} exact blur-alias and common-blur inversion checks')
