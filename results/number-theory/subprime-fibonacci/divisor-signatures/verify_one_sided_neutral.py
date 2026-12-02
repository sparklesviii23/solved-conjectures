from itertools import product
for a,b in product(range(1,40),repeat=2):
 x,y=a+3*b,6*a+8*b
 u,v=3*a+5*b,10*a+26*b
 assert 2*x+5*y-10*(2*a+5*b)==4*(3*a-b)
 assert 2*u+5*v==28*(2*a+5*b) and v>3*u
 assert 3*x-y==-(3*a-b)
 x,y=5*a+15*b,2*a+4*b
 u,v=21*a+35*b,4*a+8*b
 assert 4*x+7*y-10*(4*a+7*b)==6*(3*b-a)
 assert 4*u+7*v==28*(4*a+7*b) and 3*v<u
 assert 3*y-x==-(3*b-a)
print('1,521 exact one-sided switching identities passed')
