from fractions import Fraction as F
from math import factorial
for s in range(1,13):
 z=F(2,3)**(4*s)
 for J in range(1,31):
  cost=sum(r*z**r for r in range(1,J+1))
  assert cost<z/(1-z)**2
  err=1+sum(z**r for r in range(1,J+1))
  assert err<1/(1-z)
  w=F(1,J)
  assert (w/3)**(2*s)/(2*s)>0
for K in range(1,41):
 S=1
 while F(K**(S+1),factorial(S+1))>F(1,2): S+=1
 weights=sum(F(K**j,factorial(j)) for j in range(1,S+1))
 assert weights>0 and F(K**(S+1),factorial(S+1))<=F(1,2)
print("360 exact exposure and error sums plus 40 multiplicity ceilings passed.")

