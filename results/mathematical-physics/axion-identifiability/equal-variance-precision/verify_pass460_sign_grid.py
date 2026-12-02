from fractions import Fraction as F
times=0
for K in range(2,31):
 for M in range(1,K+1):
  assert F(K*M,K**3)<=F(1,K)
  for r in range(1,5):
   N=K**(4*r+2)
   assert F(N,(M*K**(2*r))**2)==F(K*K,M*M)
   times+=1
print(f'{times} rational separation-resource scalings and mesh checks')
