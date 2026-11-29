import numpy as np
from itertools import product
lams=np.array([0., .35, 1.4])
u=np.array([.62,.27,.11]); w=np.sqrt(u)
T=np.array([sum(u[j]/(lams[i]-lams[j]) for j in range(3) if j!=i) for i in range(3)])
nu=u*T
seen=0
for a,b,v1,v2 in product((.5,1.),(.75,1.),(.2,1.3),(.1,1.3)):
 for z in (1000.,3000.):
  Q=a*v1*v1+b*v2*v2;M=a*v1+b*v2; L=a+b;D=v1-v2
  def U(v,l):
   s,B=np.linalg.eigh(z*np.diag(lams)+v*np.outer(w,w))
   return (B*np.exp(-1j*l*s))@B.T
  exact=w@U(v2,b)@U(v1,a)@w
  phase=np.exp(-1j*(lams*L*z+u*M))
  A0=u@phase
  A1=(u*((v1+v2)*T-1j*nu*Q))@phase
  for i,j in product(range(3),repeat=2):
   if i==j:continue
   A1+=D*u[i]*u[j]/(lams[i]-lams[j])*np.exp(-1j*(z*(lams[i]*a+lams[j]*b)+u[i]*v1*a+u[j]*v2*b))
  assert abs(exact-A0-A1/z)*z*z < 100
  if a!=b and D:
   mixed=sorted((abs(lams[i]*a+lams[j]*b-lams[k]*L),i,j,k) for i,j,k in product(range(3),repeat=3) if i!=j)
   F=(lams[-1]-lams[0])*L;g=min(np.diff(lams))
   assert abs(mixed[-1][0]-(F-g*min(a,b)))<1e-12 and mixed[-1][0]>mixed[-2][0]+1e-7
  seen+=1
print(seen,'three-flavor matrix and interior-frequency diagnostics passed.')
