from fractions import Fraction as F
times=0
for y,z,w in ((F(2,5),F(1,4),F(1,5)),(F(21,50),F(33,100),F(2922,10000))):
 R=(1-z)/(1-y); v=(5*y-R)/15
 for x in [F(i,100) for i in range(1,25)]:
  u=x-v
  a=28*z+35*y*y-84*v*R-210*v*y-315*v*u
  b=7*(2-R)**2-21*x*(5*y-R)
  assert a==b
  times+=1
for i in range(25,100):
 t=F(i,100); assert 7*(1-t)**2<=3*(1+t+t*t)
print(f'{times} rational fourth-jet reductions and 75 uniqueness guard checks')
