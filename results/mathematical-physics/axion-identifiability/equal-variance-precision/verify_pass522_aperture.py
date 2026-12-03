from fractions import Fraction as F
from math import factorial
n=0
for B in [F(1,3),F(2,5),F(1),F(19,5)]:
 for d in [F(1,100),F(1,1000),F(2,7)]:
  for a2 in [F(0),F(1,7),F(3,5),F(1)]:
   new=(B*a2+d)/(B+d)
   assert 0<new<=1 and new>=a2
   assert -d+(B+d)*new==B*a2
   assert new-a2<=d/B
   n+=1
for q in range(1,61):
 for j in range(q):
  assert factorial(j)*factorial(q-j-1)*2**(q-1)>=factorial(q-1)
  n+=1
print(f"{n} exact coefficient and Lagrange denominator checks")
