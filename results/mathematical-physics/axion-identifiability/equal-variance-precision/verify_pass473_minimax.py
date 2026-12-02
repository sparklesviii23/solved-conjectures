from fractions import Fraction as F
from math import factorial
# Upper triangular elimination coefficients for arbitrary physical moments.
count=0
for i in range(1,11):
 x=F(i,115)
 for j in range(1,10):
  y=F(j,10); m2=x*y; z=F(1,8); w=F(1,80); h=F(1,1300)
  a=-1-3*x/(1-y); b=3*x*x/(1-y)
  assert (1+a)*x+b==0
  assert m2+3*x*x+a*m2+b+6*x*(a*x+b)==0
  assert x*(1+6*x)-(m2+6*x*x)==x-m2
  def D3(z):
   R=(1-z)/(1-y)
   return 45*x*x*((5*y-R)/15-x)
  def D4(w):
   R=(1-z)/(1-y)
   return x*x*(28*z+35*y*y-3*(1-w)/(1-y)-x*(84*R+210*y))
  assert D3(z+h/x)-D3(z)==3*x/(1-y)*h
  assert D4(w+h/x)-D4(w)==3*x/(1-y)*h
  count+=1
# X^6 minus the monic node polynomial is its degree-five interpolant.
for step in range(1,31):
 nodes=[0]+[(j+step)**2 for j in range(1,6)]
 poly=[1]
 for z in nodes:
  out=[0]*(len(poly)+1)
  for i,v in enumerate(poly): out[i]-=z*v; out[i+1]+=v
  poly=out
 assert -poly[5]==sum(nodes)>0
 for z in nodes:
  assert sum(-p*z**i for i,p in enumerate(poly[:6]))==z**6
 assert F(2,factorial(12))*sum(nodes)>0
print(count,'exact Jacobian cases and 30 node-polynomial certificates passed.')

