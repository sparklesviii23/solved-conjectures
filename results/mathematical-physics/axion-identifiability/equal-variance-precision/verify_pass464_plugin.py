from fractions import Fraction as F
times=0
for hq in range(10,31):
 x=F(1,hq)
 for e in (F(1,100),F(1,20),F(1,10)):
  for k in range(2,7):
   p=-x+x**k
   ph=p+e*x
   fixed=F(3,2)*p
   assert abs(fixed/ph-fixed/p)<=3*e
   times+=1
print(f'{times} rational plug-in guard comparisons')
