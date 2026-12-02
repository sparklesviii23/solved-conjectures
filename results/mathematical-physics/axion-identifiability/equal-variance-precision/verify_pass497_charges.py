from fractions import Fraction as F
from itertools import product
from math import comb, factorial
checks=0
for P,m,K,r in product(range(1,13),(F(1),F(2),F(5),F(19)),(F(1),F(5,2)),(F(1,2),F(4,5))):
 for j in range(1,P+1):
  exact=sum(F(comb(j,a)**2*factorial(a))*(K/m)**a*r**(2*(j-a)) for a in range(1,j+1))
  assert exact <= (1+K*j/m)**j-1 <= K*j*j/m*(1+K*j/m)**(j-1)
  checks+=1
for B in (1,2,3):
 for b in product((F(0),F(1,3),F(1),F(4)),repeat=B):
  for v in product((F(1,10),F(2),F(5)),repeat=B):
   seq=sorted(zip(b,v))
   fixes=[]
   for n in range(1,B+1):
    active=seq[:n]
    lam=sum(x/y for x,y in active)/(1+sum(x*x/y for x,y in active))
    if lam==sum(x*max(0,1-lam*x)/y for x,y in seq):fixes.append(lam)
   assert fixes and len(set(fixes))==1
   lam=fixes[0]
   w=[max(0,1-lam*x)/y for x,y in seq]
   inv=1/sum(w)
   w=[z*inv for z in w]
   bias=sum(x*z for (x,y),z in zip(seq,w))
   assert sum(w)==1 and bias**2+sum(y*z*z for (x,y),z in zip(seq,w))==inv
   assert all(y*z+x*bias==inv if z else x*bias>=inv for (x,y),z in zip(seq,w))
   checks+=1
print(f'Pass497: {checks} exact variance-envelope and pooling-KKT checks.')
