from fractions import Fraction as F
times=0
for q in range(1,8):
 for m in range(1,8):
  for z in range(2,12):
   h=F(1,z); N=z**(2*(q+m)); rootN=z**(q+m)
   assert rootN**2==N
   assert h**(q+m-1)==1/(rootN*h)
   times+=1
print(f'{times} rational fixed-menu risk balances')
