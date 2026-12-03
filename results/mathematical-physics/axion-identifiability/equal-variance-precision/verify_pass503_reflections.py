from fractions import Fraction as F
checks=0
for a in range(-10,11):
 for b in range(1,14):
  x=F(a,b)
  assert 2-(-x)==2+x
  assert -(2-x)==x-2
  for k in range(-10,11):
   assert x+2*k-F(2*k)==x
   checks+=1
# Exact smooth-profile scale accounting for a bounded-band perturbation.
for N in (1,10,100,1000,10**6):
 for K in (F(0),F(1,4),F(5),F(100)):
  h=1/(N*(1+K))
  assert N*(1+K)**4*h**4==F(1,N**3)
  checks+=1
print(f'Pass503: {checks} exact reflection-composition and KL-scaling checks.')
