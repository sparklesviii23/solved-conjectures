from fractions import Fraction as F
n=0
for C in [1,2,7,9]:
 for q in range(1,80):
  s=F(0)
  for j in range(1,30):
   s+=F(2*C,(1+j*q)**2)
   assert s<=F(4*C,q*q)
   n+=1
for B in [F(1,3),F(2,5),F(1),F(19,5)]:
 for p0 in [F(0),F(1,10),F(2,3),F(1)]:
  for d in [F(1,12),F(1,100),F(1,1000)]:
   p1=(B*p0+d)/(B+d)
   assert 0<p1<=1 and -d+(B+d)*p1==B*p0 and p1-p0<=d/B
   n+=1
print(f"{n} exact row-sum and central alias identities")
