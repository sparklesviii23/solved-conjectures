from fractions import Fraction as F
cases=0
for i in range(4,86,4):
 for j in range(i+1,100,7):
  for q in (F(1,7),F(2,5),F(6,7)):
   W=(F(i,100),F(j,100)); A=(1-q,q)
   y,z,w,k=(sum(a*b**r for a,b in zip(A,W)) for r in range(1,5))
   R=(1-z)/(1-y); x=y/8; v0=(5*y-R)/15
   A4=(1-w)/(1-y); A5=(1-k)/(1-y)
   for v in (x/2,2*x,F(1,7)):
    u=x-v; G=F(5,4); Galt=G*x/v
    if not u: continue
    a,b,c,d,e=[x*t for t in (F(1),y,z,w,k)]
    f,g,h,l,m=[v*(t+3*u*(1-t)/(1-y)) for t in (F(1),y,z,w,k)]
    E3=G*(c+15*a*b)-Galt*(h+15*f*g)
    E4=G*(d+28*a*c+35*b*b)-Galt*(l+28*f*h+35*g*g)
    E5=G*(e+45*a*d+210*b*c)-Galt*(m+45*f*l+210*g*h)
    assert E3==45*G*x*u*(v0-v)
    Q4=lambda s:28*z+35*y*y-3*A4-s*(84*R+210*y+315*(x-s))
    Q5=lambda s:45*w+210*y*z-3*A5-s*(135*A4+630*(y*R+z)+1890*(x-s)*R)
    assert E4==G*x*u*Q4(v) and E5==G*x*u*Q5(v)
    L4=693+630; L5=6075+7560
    assert 315*x*v*abs(G*x*u)<=6*abs(E4)+F(5,12)*abs(E5)+(6*L4+F(5,12)*L5+315)*abs(E3)/45
    cases+=1
# Exact degree-five extraction on six fixed squared-frequency nodes.
nodes=[F(j*j) for j in range(6)]
M=[[x**j for j in range(6)]+[F(i==j) for j in range(6)] for i,x in enumerate(nodes)]
for j in range(6):
 i=next(i for i in range(j,6) if M[i][j]); M[i],M[j]=M[j],M[i]
 p=M[j][j]; M[j]=[x/p for x in M[j]]
 for r in range(6):
  if r!=j:
   p=M[r][j]; M[r]=[a-p*b for a,b in zip(M[r],M[j])]
for j in range(6):
 for d in range(6):
  assert sum(M[j][6+i]*x**d for i,x in enumerate(nodes))==int(j==d)
assert cases>1000
print(cases,"joint residual bounds and 36 exact interpolation checks passed.")

