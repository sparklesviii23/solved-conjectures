from fractions import Fraction as F
from itertools import product
from math import comb, factorial
checks=0
for j,k in product(range(8),repeat=2):
 for x,K,mu in ((F(-3,4),F(2),F(3,2)),(F(0),F(5,2),F(1)),(F(5,9),F(6),F(3,4))):
  for d,c in ((F(2,3),F(-2,3)),(F(3,7),F(3,7)),(F(0),F(-2))):
   def cov(l,h):
    return sum(comb(l,a)*comb(h,a)*factorial(a)*(K/mu)**a*x**(l+h-2*a)
               for a in range(1,min(l,h)+1))
   left=sum(comb(j,l)*comb(k,h)*d**(j+k-l-h)*c**(l+h)*cov(l,h)
            for l,h in product(range(j+1),range(k+1)))
   right=sum(comb(j,a)*comb(k,a)*factorial(a)*(c*c*K/mu)**a*(d+c*x)**(j+k-2*a)
             for a in range(1,min(j,k)+1))
   assert left==right
   checks+=1
print(f'Pass496: {checks} exact affine-factorial covariance checks.')
