from fractions import Fraction as F
times=0
for q in range(1,7):
 for m in range(1,7):
  for z in range(2,11):
   T=z**(2*(q+m))
   C=z**(2*(q+m-1))
   assert C<T
   assert F(1,z**(q+m-1))**2==F(1,C)
   times+=1
print(f'{times} rational auxiliary-dose order balances')
