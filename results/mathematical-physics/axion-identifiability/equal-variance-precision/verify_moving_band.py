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
for m in range(2,15):
 for A,B in [(Q(4,5),Q(1,2)),(Q(19,20),Q(2,3)),(Q(11,12),Q(-1,5))]:
  h=Q(1,2*m)
  Y={-1:1/(A-B),1:1/(A-B),0:-(A+B)/(A-B)}
  values=[{0:Q(1)},Y]
  for i in range(1,m):values.append(add(scale(conv(Y,values[i]),2),scale(values[i-1],-1)))
  for k in range(1,m//2+1):
   p=add(values[m],scale(values[m-k],-sum(values[m].values())/sum(values[m-k].values())))
   s=sum(c*(i*h)**2 for i,c in p.items())
   assert s>0
   eta=scale(p,1/s)
   assert not sum(eta.values()) and sum(c*(i*h)**2 for i,c in eta.items())==1
   assert max(abs(i*h) for i in eta)<=Q(1,2)
   checks+=1
print(f'{checks} exact constrained Chebyshev normalization, variance and support checks')
