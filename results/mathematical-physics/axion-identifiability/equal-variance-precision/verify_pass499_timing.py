from fractions import Fraction as F
from itertools import product
checks=0
# Exact moment identities for two arbitrary three-time acquisition profiles on a quadratic drift.
T=[F(-1,2),F(0),F(1,2)]
P=[(F(a,4),F(b,4),F(4-a-b,4)) for a in range(5) for b in range(5-a)]
for p,q in product(P,repeat=2):
 for slope,curve in product((F(-2),F(0),F(1)),repeat=2):
  tp=sum(a*t for a,t in zip(p,T)); tq=sum(a*t for a,t in zip(q,T))
  vals=[slope*t+curve*t*t for t in T]
  mp=sum(a*x for a,x in zip(p,vals)); mq=sum(a*x for a,x in zip(q,vals))
  sp=sum(a*(x-mp)**2 for a,x in zip(p,vals))
  assert sp==sum(a*x*x for a,x in zip(p,vals))-mp*mp
  assert abs(mp-mq)<=abs(slope*(tp-tq))+abs(curve)/4
  if tp==tq: assert mp-mq==curve*sum((a-b)*t*t for a,b,t in zip(p,q,T))
  checks+=1
# Convex means of consecutive disjoint time segments cannot inflate total variation.
for D in product(map(F,(-2,-1,0,1,2)),repeat=4):
 V=sum(abs(a-b) for a,b in zip(D,D[1:]))
 for p,q in product((F(0),F(1,4),F(1,2),F(1)),repeat=2):
  a=p*D[0]+(1-p)*D[1]; b=q*D[2]+(1-q)*D[3]
  assert abs(a-b)<=V
  assert abs(D[0]-D[1])+abs(D[2]-D[3])<=V
  checks+=1
print(f'Pass499: {checks} exact timing-moment and variation checks.')
