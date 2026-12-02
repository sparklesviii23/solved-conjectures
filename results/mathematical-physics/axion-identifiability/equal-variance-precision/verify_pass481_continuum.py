from fractions import Fraction as F
from math import comb
# Subtracting zero rates fixes the affine offset exactly.
for g in range(1,11):
 for h in range(1,11):
  for b in range(-2,3):
   for j in range(7):
    f=F(j,6); lam=F(g,h); v=1+lam*(f*f-1)
    assert b+g*f*f==b+g-h+h*v
# The Fourier coefficient extractor: extracting the z^k term from
# Re H on a circle kills conjugate and lower terms algebraically.
for k in range(1,21):
 for m in range(0,21):
  terms={m:F(1,2),-m:F(1,2)} if m else {0:F(1)}
  assert 2*terms.get(k,F(0))==int(m==k)
for j in range(1,21):
 z=F(1,2**j); eta=z**4
 assert (z*z+eta)**4<=8*(z**8+eta**4)
print("3500 affine identities, 420 Fourier coefficient identities, and 20 bias checks passed.")

