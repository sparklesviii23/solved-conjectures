from fractions import Fraction as F
from itertools import product

# Phases in turns, with old B = I. Domain [-1,1]^3;
# feasible changes each component <=2, so relative wrap coordinates <=4.
L=(1,11,121)
rho=(0,1,0)
extra=(0,0,1)
pairs=[h for h in product(range(-4,5),repeat=3) if h!=(0,0,0)]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert min(abs(dot(L,h)) for h in pairs)==1
epsilon=F(1,5)
assert epsilon*2<1
det=L[0]*rho[1]*extra[2]
assert det!=0
# Scale all rows by 1/1000 so that calibrated observed differences cannot wrap.
absrow1=[F(x,1000) for x in L]
absrow2=[F(x,1000) for x in extra]
absrow3=[(a+epsilon*b)/1000 for a,b in zip(L,rho)]
assert all(2*sum(map(abs,r))<1 for r in [absrow1,absrow2,absrow3])
# Independent unknown phases per sensor/group; exact equivalence check by residues.
p=7
classes={}
for a,b,c in product(range(p),repeat=3):
 key=((b-a)%p,(c-a)%p)
 orb={((a+s)%p,(b+s)%p,(c+s)%p) for s in range(p)}
 if key in classes: assert classes[key]==orb
 else: classes[key]=orb
# Calibrating only line 1 cannot distinguish a unit wrap on line 2.
v1=(0,0,0); v2=(0,0,0); v2_alt=(1,0,0)
assert all((a-b)%1==0 for a,b in zip(v2,v2_alt))
print("Exact replay: 728 nonzero wrap vectors, 343 nuisance fixtures, and single-line counterexample.")
