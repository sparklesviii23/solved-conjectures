from fractions import Fraction as F
def calc(s):
 y=(1-s)/10+9*s/10
 z=(1-s)/100+81*s/100
 w=(1-s)/1000+729*s/1000
 R=(1-z)/(1-y)
 v=(5*y-R)/15
 x=(7*(2-R)**2-3*(1-w)/(1-y))/(21*(5*y-R))
 assert F(0)<x<F(9,100) and F(57,50)<R<F(59,50)
 assert x*((1-s)*10+s*F(10,9))<1
 u=x-v; t=v/x
 m1,m2,m3,m4=x,x*y,x*z,x*w
 n1,n2,n3=v,v*(y+3*u),v*(z+3*u*R)
 n4=t*(m4+28*m1*m3+35*m2*m2)-28*n1*n3-35*n2*n2
 s0=t*(1-3*u/(1-y))
 assert n2-n1==s0*(m2-m1) and n3-n1==s0*(m3-m1) and n4-n1==s0*(m4-m1)
 return x-v
assert calc(F(2,5))>0 and calc(F(41,100))<0
for j in range(4000,4101):
 calc(F(j,10000))
print('exact sign bracket and 101 rational fourth-jet affine identities passed')
