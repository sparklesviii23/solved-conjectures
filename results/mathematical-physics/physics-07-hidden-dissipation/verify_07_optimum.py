from random import Random
from math import sqrt, log, atanh, cosh, acosh
rng=Random(7)
n=0
for _ in range(12000):
 l=0.5+2*rng.random()
 h=l+0.05+8*rng.random()
 m=l*(.01+.98*rng.random())
 beta=l*h/(l+h-m); d=sqrt(1-m/beta);g=(l+h-2*beta)/(2*beta)
 if n%4==0:
  u,v=beta*(1+d),beta*(1-d)
 else:
  u=l+(h-l)*(.001+.998*rng.random())
  v=m*(.001+.998*rng.random())
 a=(m-v)/(u-v)
 b=(u-l)*(h-u)/(u-v);c=(l-v)*(h-v)/(u-v)
 t1=(a*v+c)/(l*h);t2=((1-a)*u+b)/(l*h)
 E=u*t1
 j=E-a
 visible=j*log(E*(1-a)/((1-E)*a))
 internal=j*log((c*t2)/(b*t1))
 lower_v=4*d*atanh(d);lower_i=2*d*atanh(d/g)
 assert visible >= lower_v-1e-8 and internal >= lower_i-1e-8
 if n%4==0:
  assert abs(visible-lower_v)<1e-8 and abs(internal-lower_i)<1e-8
 n+=1
print(n,'numerical checks of each sharp bound and 3000 attaining instances.')
