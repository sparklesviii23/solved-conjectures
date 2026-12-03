from fractions import Fraction as F
from itertools import product
from math import prod
checks=0
for q in range(1,21):
 rho=prod(1-F(1,j*j) for j in range(2,q+2))
 assert rho==F(q+2,2*(q+1)) and rho>F(1,2)
 checks+=1
 for a,h in product((F(1),F(2),F(4)),(F(1,10000000),F(1,1000000),F(1,100000))):
  # Algebraic proxy for the cofactor asymptotic; the exact cosine pair is
  # established by the determinant proof, not by these rational proxies.
  ap,am=a+h,a-h
  fp,fm=a+rho*h,a-rho*h
  denom=ap/fp**2-am/fm**2
  ss=-8*(ap-am)/denom
  assert ss>0 and 2*ap+ss*ap/(4*fp**2)==2*am+ss*am/(4*fm**2)
  checks+=1
for gain,t in product((F(1),F(3,2),F(4)),(F(1,9),F(2,7),F(1,2),F(3,4))):
 a=gain*t*t/4;d=gain*t*(1-t)
 assert 2*a+d*d/(4*a)==gain*((1-t)**2+t*t/2)
 assert t==4*a/(4*a+d)
 checks+=1
print(f'Pass502: {checks} exact telescope, equality and receiver-coordinate checks.')
