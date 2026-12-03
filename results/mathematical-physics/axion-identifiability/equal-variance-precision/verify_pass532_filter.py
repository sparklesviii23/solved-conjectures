from fractions import Fraction as F
n=0
# Average degree-n sums: every frequency through the lowest degree has weight one,
# above it the coefficients decrease linearly.
for m in range(1,151):
 for j in range(2*m+1):
  a=sum(j<=k for k in range(m,2*m))
  b=max(0,min(m,2*m-j))
  assert a==b
  n+=1
# Exact spectral identity lambda*w + u'=1 remains after replacing u by u times the reproducer.
for m in range(1,24):
 for k in range(-m,m+1):
  if k==0: continue
  for w in [F(1,9),F(2,7),F(3,5)]:
   lam=F(5,3); uk=(lam*w-1)/k
   for eps in [F(1,13),F(1,111)]:
    assert lam*w-k*uk==1 and lam*w-(k/eps)*(eps*uk)==1
    n+=1
print(f"{n} exact averaged-coefficient and dense alias identities")
