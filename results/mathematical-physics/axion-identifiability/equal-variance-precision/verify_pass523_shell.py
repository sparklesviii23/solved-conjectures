from fractions import Fraction as F
n=0
for m in range(2,100):
 ks=range((m+1)//2,m+1)
 assert len(ks)>=m/2
 for j in ks:
  assert F(1,2)<=F(j,m)<=1
  n+=1
 for K in range(1,len(ks)+1):
  weights=[F(1,K)]*K
  assert sum(weights)==1 and sum(abs(x) for x in [-1]+weights)==2
  n+=1
for B in [F(1,3),F(2,5),F(1),F(19,5)]:
 for p0 in [F(0),F(1,10),F(2,3)]:
  for p1 in [F(3,4),F(6,7),F(7,8)]:
   d=B*(p1-p0)/(1-p1)
   assert d>0 and -d+(B+d)*p1==B*p0
   n+=1
print(f"{n} exact shell, exposure-weight and alias identities")
