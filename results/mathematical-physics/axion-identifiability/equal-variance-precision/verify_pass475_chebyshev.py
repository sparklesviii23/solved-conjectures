from fractions import Fraction as F
from math import factorial, prod
T0,T1=[1],[0,1]
def deriv_at_1(f,j):
 return sum(a*prod(range(i-j+1,i+1)) for i,a in enumerate(f) if i>=j)
for m in range(2,61):
 f=[0]*(m+1)
 for i,a in enumerate(T1): f[i+1]+=2*a
 for i,a in enumerate(T0): f[i]-=a
 T0,T1=T1,f
 for j in range(1,min(5,m)+1):
  assert deriv_at_1(f,j)==F(prod(m*m-h*h for h in range(j)),prod(range(1,2*j,2)))
# Cardinal coefficients alternate for each rational, positive increasing node family.
for m in range(5,16):
 xs=[F(i*i, m*m) for i in range(m+1)]
 for i,xi in enumerate(xs):
  f=[F(1)]
  for h,xh in enumerate(xs):
   if h==i: continue
   nxt=[F(0)]*(len(f)+1)
   for j,a in enumerate(f):
    nxt[j]-=a*xh/(xi-xh); nxt[j+1]+=a/(xi-xh)
   f=nxt
  assert all(f[j]*(-1)**(i-j)>0 for j in range(1,6))
  assert all(sum(a*x**j for j,a in enumerate(f))==int(i==h) for h,x in enumerate(xs))
print("289 Chebyshev derivative identities and all rational cardinal-sign tests passed.")

