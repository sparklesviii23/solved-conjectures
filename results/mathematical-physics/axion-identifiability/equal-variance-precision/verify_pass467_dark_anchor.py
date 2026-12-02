from fractions import Fraction as F
times=0
for L in range(3,60):
 for x in (F(1,4),F(1,3),F(3,4)):
  m1,m2,mL=x,x*x,x**L
  G=F(5,3); d,e=G*m1,G*(m2/12+m1*m1/4)
  t=(12*e-d*(m2-mL)/(m1-mL))/(3*d*d)
  assert t-1/G==mL*(m1-m2)/(3*d*m1*(m1-mL))
  times+=1
print(f'{times} rational high-moment anchor bias identities')
