from fractions import Fraction as F
cases=0
for i in range(1,87,2):
 for j in range(i+1,100,7):
  for q in (F(1,7),F(2,5),F(6,7)):
   W=(F(i,100),F(j,100)); weights=(1-q,q)
   y,z,w,k=(sum(a*b**r for a,b in zip(weights,W)) for r in range(1,5))
   R=(1-z)/(1-y); mu=R-1
   nu=sum(a*(1-b)*b**2 for a,b in zip(weights,W))/(1-y)
   tau=sum(a*(1-b)*b**3 for a,b in zip(weights,W))/(1-y)
   A4=(1-w)/(1-y)
   assert A4==1+mu+nu and (1-k)/(1-y)==A4+tau
   v=(5*y-R)/15
   if v<=0: continue
   x=y/8; u=x-v
   if not u: continue
   G=F(5,4); Galt=G*x/v; Gmax=max(G,Galt); d=G*x
   qj=(F(1),y,z,w,k)
   m1,m2,m3,m4,m5=[x*q for q in qj]
   n1,n2,n3,n4,n5=[v*(q+3*u*(1-q)/(1-y)) for q in qj]
   H4=lambda a,b,c,d:d+28*a*c+35*b*b
   H5=lambda a,b,c,d,e:e+45*a*d+210*b*c
   E4=G*H4(m1,m2,m3,m4)-Galt*H4(n1,n2,n3,n4)
   E5=G*H5(m1,m2,m3,m4,m5)-Galt*H5(n1,n2,n3,n4,n5)
   N=7*(2-R)**2-3*A4
   residual=-F(12,5)*(1-4*mu)*(4-mu)*(1+mu)+(27*mu-21)*(nu-mu**2)-3*(tau-mu**3)
   assert E4==G*x*u*(N-315*x*v)
   assert E5-6*R*E4==G*x*u*residual
   assert residual<0 if mu<F(1,4) else N<=0
   assert 315*d**4*abs(1/G-1/Galt)/Gmax**2<=6*abs(E4)+F(5,12)*abs(E5)
   cases+=1
assert cases>=500
print(cases,"exact fifth-jet cancellations, exclusion, and noise margins verified.")

