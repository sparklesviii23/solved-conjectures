from fractions import Fraction as F
times=0
for r in range(1,5):
 for k in range(2,20):
  assert F(1,k**(2*r))**2 == F(1,k**(4*r))
  for m in range(1,k+1):
   N=(m*k**(2*r))**2
   assert F(1,m*k**(2*r))**2 == F(1,N)
   times+=1
print(f'{times} rational bandwidth-setting tradeoffs')
