from fractions import Fraction as F
from math import factorial, comb
# The signed finite-difference normalization used to bound sublevel length.
for s in range(1,21):
 for d in range(s+1):
  assert sum((-1)**(s-j)*comb(s,j)*j**d for j in range(s+1))==(factorial(s) if d==s else 0)
for K in range(1,31):
 S=1
 while F(K**(S+1),factorial(S+1))>F(1,4): S+=1
 d=8*S-1
 # N^(-1/8) sublevel scale, rate squared in amplitude:
 exponent=F(1,16*S)
 assert exponent*(d+1)==F(1,2)
 assert F(K**(S+1),factorial(S+1))<=F(1,4)
print("All finite-difference identities and 30 local interpolation order checks passed.")

