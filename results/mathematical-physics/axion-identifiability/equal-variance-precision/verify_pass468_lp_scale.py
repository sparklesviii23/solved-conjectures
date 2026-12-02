from fractions import Fraction as F
times=0
for m in range(2,7):
 for n in range(1,m+1):
  for z in range(2,10):
   L=z**m; C=z**(2*n)
   gain_bias=F(1,z**n)
   assert gain_bias**2==F(1,C)
   assert gain_bias**m==F(1,L**n)
   times+=1
print(f'{times} rational Lp dose-degree balances')
