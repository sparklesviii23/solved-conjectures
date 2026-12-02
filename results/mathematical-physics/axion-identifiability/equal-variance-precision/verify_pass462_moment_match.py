from fractions import Fraction as F
times=0
for L in range(1,8):
 for s in range(-5,6):
  if not s: continue
  # The constant term of (D-s)^L applied to a constant is (-s)^L.
  # On degree <=L its diagonal in degree order is the same nonzero value.
  for degree in range(L+1):
   p=[F(0)]*degree+[F(1)]
   for _ in range(L):
    p=[-s*p[i]+((i+1)*p[i+1] if i<degree else 0) for i in range(degree+1)]
   assert p[-1]==(-s)**L
   times+=1
print(f'{times} rational exponential-polynomial operator checks')
