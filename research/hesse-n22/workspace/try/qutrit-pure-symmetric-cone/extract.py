from asymmetric import *
import json
from certify import score,F,root
from itertools import product
d=np.load("sharpen.npz")
z=[round(float(t)*10**10) for t in d['z']]
open("coeff.json","w").write(json.dumps(z)+"\n")
Z=[F(t,10**10)for t in z]
f=make(np.array(z)/1.e10)
e=0.
for u,r,t,a in product([F(1,2),F(2,7),F(1,8),F(9,8)],[-1,F(-1,4),F(1,3),1],[F(1,4),F(1,3)],[F(3,10),F(1,7)]):
    x=u*u/(1+u*u)
    y=u/(1+u*u)
    w=score(x,r,t,a,(1-t)/2-a,Z,y)
    g=f(list(map(float,[x,r,t,a,0,0])))
    e=max(e,abs(float(w)-g))
print("profile agreement",e)
assert e<1.e-11
for v in [[598752,-256458,202697,315764],[224146,-1000000,124273,416370]]:
    x,r,t,a=[F(j,10**6) for j in v]
    b=(1-t)/2-a
    L=min(score(x,r,t,a,b,Z,U)for U in root(x*(1-x)))
    assert L>F(3,1000)
    print("old obstruction lower score in 1e-10",L*10**10//1)
