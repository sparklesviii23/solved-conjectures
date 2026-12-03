from fractions import Fraction as F
from math import factorial
checks=0
# Exact Lagrange basis denominator for spaced nodes.
for n in range(1,30):
 for h in (F(1,3),F(2,7),F(3,8)):
  nodes=[j*h for j in range(n+1)]
  for i,s in enumerate(nodes):
   den=F(1)
   for j,t in enumerate(nodes):
    if i!=j:den*=s-t
   assert abs(den)==h**n*factorial(i)*factorial(n-i)
   checks+=1
# Exact imaginary-part and reflection defect path at the symbolic index level.
for k in range(2,80):
 m=F(1,4*k*(k+1))
 assert (k+1)*m < F(1,k)
 n=k**5
 assert F(k*k,1)/(m*n) <= F(8,k)
 checks+=1
print(f'Pass504: {checks} exact interpolation-denominator and zero-avoidance scale checks.')
