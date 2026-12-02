from fractions import Fraction as F
from math import isqrt
for n in range(101,301):
 eps=F(1,n); mu=F(1,4)-eps; R=1+mu
 T=[mu+j*eps/10 for j in range(-2,3)]
 N=7*(1-mu)**2-3*(1+sum(T)/5+sum(w*w for w in T)/5)
 assert N==15*eps+F(197,50)*eps**2 and 0<N<F(151,1000)
 q=[1/(1-w) for w in T]; Q0=[u/sum(q) for u in q]
 y0=sum(t*w for t,w in zip(Q0,T))
 qstar=5*N/7
 assert min(T)>F(238,1000) and y0<R/5 and qstar<F(1,9)
 # Exact rational approximants bracketing the positive coalescence root.
 D=10**8
 lo=F(isqrt(qstar.numerator*D*D//qstar.denominator)-1,D)
 hi=lo+F(3,D)
 assert 0<lo and lo**2<qstar<hi**2
 for s in (lo,hi):
  y=(R+s)/5; th=(y-y0)/(1-y0); assert 0<th<1
  Q=[(1-th)*u for u in Q0]+[th]; W=T+[F(1)]
  z=sum(a*b*b for a,b in zip(Q,W)); w=sum(a*b**3 for a,b in zip(Q,W))
  assert (1-z)/(1-y)==R
  x=N/(21*s); v=s/15; assert x!=v and x*sum(a/b for a,b in zip(Q,W))<1
  u=x-v; t=v/x; m1,m2,m3,m4=x,x*y,x*z,x*w
  n1,n2,n3=v,v*(y+3*u),v*(z+3*u*R)
  n4=t*(m4+28*m1*m3+35*m2*m2)-28*n1*n3-35*n2*n2
  a=t*(1-3*u/(1-y))
  assert a>0 and [n2-n1,n3-n1,n4-n1]==[a*(mj-m1) for mj in (m2,m3,m4)]
print("400 exact rational fourth-jet alias identities near the sharp threshold.")

