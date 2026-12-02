from fractions import Fraction as F
times=0
for K in range(2,31):
 for r in range(4):
  N=K**(4*r+2)
  for M in range(1,K+1):
   assert F(1,M*K**(4*r+1))*N==F(K,M)
   times+=1
print(f'{times} rational risk scaling checks')
