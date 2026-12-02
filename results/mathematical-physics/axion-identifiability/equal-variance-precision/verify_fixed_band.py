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
def total(a):return sum(a.values())
checks=0
for m in range(1,21):
 for b,a in [(Q(3,5),Q(4,5)),(Q(0),Q(3,4)),(Q(-5,12),Q(1,12))]:
  h=Q(1,2*(m+1))
  y={-1:1/(a-b),1:1/(a-b),0:-(a+b)/(a-b)}
  old={0:Q(1)}; p=y
  for _ in range(1,m):old,p=p,add(scale(conv(y,p),2),scale(old,-1))
  diff=scale({-1:Q(1,2),1:Q(1,2),0:Q(-1)},1/h**2)
  eta=conv(diff,scale(p,1/total(p)))
  assert not total(eta) and sum(c*(i*h)**2 for i,c in eta.items())==1
  assert max(abs(i*h) for i in eta)<=Q(1,2)
  checks+=1
print(f'{checks} exact signed-convolution normalization, variance and support checks')
