from fractions import Fraction as Q
checks=0
for s0 in range(2,19):
 s=Q(s0,20);u=s*s;v=(1-s)**2;G=Q(11,7)
 for i in range(2,9):
  for j in range(2,9):
   if i==j:continue
   vm,vp=Q(i,15),Q(j,15)
   km,kp=-2*vm**2,-2*vp**2
   dv,k=vm-vp,km-kp
   lm,lp=8*dv+Q(4,3)*k/dv,8*dv-Q(4,3)*k/dv
   d1,d2=G*vm*u,G*vp*v
   e1,e2=G*u*u*(Q(4,3)*km+8*vm*vm),G*v*v*(Q(4,3)*kp+8*vp*vp)
   def H(t):
    x=t*t;y=(1-t)**2
    return e1/x**2-e2/y**2-lm*d1/x-lp*d2/y
   assert H(s)==0 and (d1/u-d2/v)/dv==G and e1>0
   if k/dv<=-6*abs(dv):
    assert lm<=0<=lp and H(s+Q(1,1000))<0<H(s-Q(1,1000))
   checks+=1
print(f'{checks} exact relative-gain jet eliminations, with monotone-branch checks')
