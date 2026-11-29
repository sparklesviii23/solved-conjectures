from fractions import Fraction as F
from itertools import product

n=0
for l,h,m in ((F(2),F(5),F(1)),(F(1),F(3),F(1,2)),(F(2),F(7),F(3,2))):
 for i,j in product(range(1,12),repeat=2):
  u=l+(h-l)*i/12
  v=m*j/12
  alpha=(m-v)/(u-v)
  b=(u-l)*(h-u)/(u-v); c=(l-v)*(h-v)/(u-v)
  T,D=l+h,l*h
  assert 0<alpha<1 and b>0 and c>0
  assert u+v+b+c==T and u*v+u*c+v*b==D
  assert alpha*u+(1-alpha)*v==m
  x=alpha*b*v;y=(1-alpha)*c*u
  t1=(alpha*v+c)/D;t2=((1-alpha)*u+b)/D
  assert alpha-u*t1==b*t1-c*t2==v*t2-(1-alpha)==(x-y)/D
  assert x/y<=m*(h-l)/(l*(h-m))<1
  assert y>=l*(l-m)**2*(h-m)/h**2
  n+=1
print(n,"exact rational checks of reconstruction, flows, and the observable positive bound.")
