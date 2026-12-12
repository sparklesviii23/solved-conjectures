"""Numerical domain regression for the sampled pair polygon."""
from kernel import Grid
import numpy as np
from polygon import polygon
g=Grid(19,[1/9],[1.],lo=1.)
k=9
assert g.x[0,k]==.5
def maxsum():return max(g.y[:,0,k]+g.z[:,0,k])
print("original sample, largest y+z",maxsum())
assert maxsum()<1
polygon(g)
print("new sample, largest y+z",maxsum())
assert maxsum()==1
# Compare against an independent LP at multiple grid entries.
from scipy.optimize import linprog
g=polygon(Grid(19,[1/9],[.4,.75,1,1.3,1.8,2.4,4.],lo=.4))
rng=np.random.default_rng(413)
ok=0;void=0
for r,(i,j) in enumerate(zip(g.i,g.j)):
    s,t=g.s[i],g.s[j]
    K,J=(10*s-t)/12,(10*t-s)/12
    for k,x in enumerate(g.x[r]):
        u=1-x
        h=np.sqrt(max(0,u*u*(K-J)**2+4*u*K*J))
        mat=[[s,0],[0,t],[s,t],[s,-t],[-s,t]]
        b=[(u*(K-J)+h)/2,(u*(J-K)+h)/2,.75*np.sqrt(u)*(s+t),u*(s-t+J),u*(t-s+K)]
        for c in rng.normal(size=(4,2)):
            z=linprog(c,mat,b,bounds=(0,u))
            if z.status==2:
                assert not g.valid[r,k]
                void+=1;continue
            val=min(c[0]*g.y[:,r,k]+c[1]*g.z[:,r,k])
            assert z.success and g.valid[r,k] and abs(z.fun-val)<1e-7,(r,k,c,z.fun,val)
            ok+=1
print("independent LP checks",ok,"infeasible cases",void)
