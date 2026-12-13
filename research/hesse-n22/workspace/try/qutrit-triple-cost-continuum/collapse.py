"""Exact diagonal obstruction to the rounded 522-channel quadratic candidate."""
from fractions import Fraction as F
import json
from itertools import permutations
from pathlib import Path
assert __debug__
def calculate(w,s,p):
    z=[F(0)]*522
    for i,j,k in permutations(range(3)):
        u,v=w[i],w[j];a,t=s[i],s[j]
        X,Y=p[i],p[j]
        x=F(X==Y)
        delta=[w[k]*(l==p[k])-(1-u*(l==X)-v*(l==Y))/4 for l in range(3)]
        E=sum(delta);f=delta[X];g=delta[Y];h=x*f
        di=-a*(1-x);dj=-t*(1-x)
        b=a*(delta[2]-delta[1-X])
        r=di*g
        pair=[a*t,di*dj,a*t*(1+x)]
        individual=[a*a,di*t,di*di]
        vary=[L*R for L in (b,r,0)for R in (t,di,dj)]
        out=[]
        for H in (1,2*x-1,2*(2*x-1)**2-1):
            for m,D in enumerate((H,H*(u+v-1),H*(u-v))):
                out.extend(q*l*D for q in pair for l in ([f-g]if m==2 else [E,f+g,h]))
                out.extend(q*l*D for q in individual for l in [E,f,g,h])
                out.extend(q*D for q in vary)
        assert len(out)==252
        r0=h-x*f
        l0=g-2*h+x*f-(1-x)*(E-f)/2
        L=[a*f,di*f,a*r0,di*r0,2*a*l0,2*di*l0,0,b/2,E*a,E*di]
        out.extend(a*H*(2*u-1)**h0*(2*v-1)**h1*q for H in [1,2*x-1,2*(2*x-1)**2-1] for h0 in range(3)for h1 in range(3)for q in L)
        assert len(out)==522
        z=[r+F(y,2)for r,y in zip(z,out)]
    return z
def sample():
    w=list(map(F,['.87','.194','.194']))
    s=list(map(F,['.77','.115','.115']))
    return w,s,[0,1,1]
if __name__=="__main__":
    w,s,p=sample()
    alpha=F(20687,300000)
    assert sum(s)==1 and max(w[0],w[1]+w[2])<1
    assert min(w)>F('.13174')and w[1]+w[2]>F('.38715')
    low=min((1-alpha)*t-2*alpha*max(s) for t in s)
    assert low>0
    z=[F(c,10**11) for c in json.loads(Path("quadratic.json").read_text())]
    assert len(z)>601 and [i for i in range(522,len(z))if z[i]]==[601]
    v=calculate(w,s,p)
    score=sum(a*b for a,b in zip(z,v))
    print("minimum shifted loss",low)
    print("score",score)
    assert score<F(-503,10000)
    print("PASS")
