from fractions import Fraction as F
cases=0
for j in range(25,92):
 for k in range(j+1,100,6):
  W=(F(j,100),F(k,100)); y=sum(W)/2; z=sum(w*w for w in W)/2; w=sum(w**3 for w in W)/2
  R=(1-z)/(1-y); mu=R-1
  v=(5*y-R)/15
  if R<F(5,4) or v<=0: continue
  x=y/8; u=x-v; G=F(5,4); Galt=G*x/v; Gmax=max(G,Galt); d=G*x
  if not u: continue
  t=v/x; m1,m2,m3,m4=x,x*y,x*z,x*w
  n1,n2,n3=v,v*(y+3*u),v*(z+3*u*R)
  n4=n1+t*(1-3*u/(1-y))*(m4-m1)
  diff=G*(m4+28*m1*m3+35*m2*m2)-Galt*(n4+28*n1*n3+35*n2*n2)
  assert diff==G*x*u*(7*(2-R)**2-21*x*(5*y-R)-3*(1-w)/(1-y))
  assert abs(diff)>=d*d*abs(1/G-1/Galt)*((4*mu-1)*(4-mu)+315*d*d/Gmax**2)
  cases+=1
assert cases>=400
print(cases,"rational fourth-jet margins verified.")

