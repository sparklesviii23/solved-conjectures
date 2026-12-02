from fractions import Fraction as F
times=0
for c in [F(-2),F(-1,4),F(0),F(1),F(5,4)]:
 for i in range(1,20):
  m1=F(i,20)
  m2=(m1*m1+m1)/2
  for G in [F(1),F(3,2),F(2)]:
   t=1/G; d=G*m1; e=G*(m2/12+m1*m1/4); R=(c-m2)/(c-m1)
   assert 3*d*d*t*t+(R*d-12*e)*t+c*(1-R)==0
   assert c*(1-R)<0 if c else c*(1-R)==0
   times+=1
print(f'{times} rational safe-anchor quadratic checks')
