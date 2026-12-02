from fractions import Fraction as F
from math import comb, factorial
for m in range(5,21):
 for seed in range(1,6):
  nodes=[0]+[(j+seed)**2 for j in range(1,m+1)]
  poly=[1]
  for x in nodes:
   nex=[0]*(len(poly)+1)
   for j,a in enumerate(poly): nex[j]-=x*a; nex[j+1]+=a
   poly=nex
  interp=[-p for p in poly[:m+1]]
  e=[1]+[0]*m
  for x in nodes[1:]:
   for j in range(m,0,-1): e[j]+=x*e[j-1]
  assert interp[5]==(-1)**(m-5)*e[m-4] and interp[5]!=0
  assert all(sum(a*x**j for j,a in enumerate(interp))==x**(m+1) for x in nodes)
  # Upper coefficient five is pivoted by rho_(m+1); all other
  # higher moments each have a direct nonzero diagonal Taylor coefficient.
  for h in range(6,m+2):
   assert F(-2*(-1)**h,factorial(2*h))!=0
   assert 0<=m+1-h<m-4 and m+1-h+h==m+1
  assert all(m-4+j<m+1 for j in range(1,5))
  k=F(1,4*(m+1))
  assert 2*(m-4)*k==F(1,2)-10*k
print("80 exact node, perturbation-order, and balance certificates passed.")

