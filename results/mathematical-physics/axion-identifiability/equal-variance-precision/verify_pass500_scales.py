from fractions import Fraction as F
from itertools import permutations, product
from math import factorial
checks=0
def vander(x):
 a=F(1)
 for i in range(len(x)):
  for j in range(i+1,len(x)):a*=x[j]-x[i]
 return a
for k in range(1,6):
 for shift in range(3):
  x=tuple(F(i+shift)**2 for i in range(k))
  y=tuple(F(j+1,k+1)**2 for j in range(k))
  limit=k*(k-1)//2
  poly=[F(0)]*(limit+1)
  for p in permutations(range(k)):
   sign=(-1)**sum(p[i]>p[j] for i in range(k) for j in range(i+1,k))
   term=[F(sign)]+[F(0)]*limit
   for i,j in enumerate(p):
    z=x[i]*y[j]
    q=[(-1)**l*z**l/factorial(2*l) for l in range(limit+1)]
    term=[sum(term[j]*q[h-j] for j in range(h+1)) for h in range(limit+1)]
   poly=[a+b for a,b in zip(poly,term)]
  want=vander(x)*vander(y)
  for h in range(k):want*=F((-1)**h,factorial(2*h))
  assert poly[:-1]==[0]*limit and poly[-1]==want!=0
  checks+=1
# Exact Lagrange reproduction including evaluation at zero off the pilot grid.
for r in range(1,9):
 nodes=[F(i*i) for i in range(1,r+1)]
 for z2 in (F(0),F(1,4),F(5,2),F(10)):
  co=[]
  for j,x in enumerate(nodes):
   w=F(1)
   for i,y in enumerate(nodes):
    if i!=j:w*=(z2-y)/(x-y)
   co.append(w)
  for h in range(r):
   assert sum(w*x**h for w,x in zip(co,nodes))==z2**h
   checks+=1
print(f'Pass500: {checks} exact leading-determinant and interpolation checks.')
