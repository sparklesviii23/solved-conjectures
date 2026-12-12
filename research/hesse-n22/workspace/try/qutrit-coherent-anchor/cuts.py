"""Exact exclusion of light contacts or small dephasing energy."""
from math import isqrt
from fractions import Fraction as Q
import json
from pathlib import Path
if not __debug__:
    raise RuntimeError("Run without -O")

def rootlo(x):
    assert x>=0
    return Q(isqrt(int(10**36*x)),10**18)
def roothi(x):
    return rootlo(x)+Q(1,10**18)

def constants():
    V=Q(79845220447136,10**14)   # lower endpoint of the flagged theorem
    v=Q(79313,10**5)
    alpha=(1-v)/3
    beta=(1-Q(397,500))/3
    u=Q(1,480)
    t=rootlo(alpha)
    y=(1+t)/2
    assert 0<4*beta<1-u
    assert roothi(beta*(1-u*y*y))+(1-rootlo(1-u))*y<t
    print("PASS six-contact deletion up to 1/480")
    R=1/alpha-2
    assert 2*V*R/3800<V-v
    print("PASS dephasing energy up to 1/3800 at any support size")

def prod(u,v):
    a,b=u
    x,y=v
    return a*x+b*y,a*y-b*x
def inner(u,v):
    vals=[prod(a,b) for a,b in zip(u,v)]
    return tuple(map(sum,zip(*vals)))
def mag2(v):
    x,y=v
    return x*x+y*y
def check(case):
    name,k,j,W=case
    assert len(W)==6 and all(len(w)==3 for w in W)
    assert 0<=k<6 and 0<=j<6
    cols=list(zip(*W))
    M=10**20
    D=[[inner(x,y) for y in cols] for x in cols]
    delta=max(Q(sum(abs(a-M*(i==h))+abs(b) for h,(a,b) in enumerate(row)),M)
              for i,row in enumerate(D))
    assert delta<Q(1,10**6)
    mass=[Q(inner(w,w)[0],M) for w in W]
    assert min(mass)>0
    small=min(mass)/(1-delta)
    f=W[j]
    flag=[Q(mag2(inner(f,w)),M*inner(f,f)[0]) for w in W]
    E=sum(min(x,s-x) for x,s in zip(flag,mass))+3*delta*sum(mass)
    assert small<=Q(1,480) or E<=Q(1,3800)
    print("PASS",name,"label",k,"min weight <=",-(-small*10**10//1),"/ 10^10",
          "energy <=", -(-E*10**10//1),"/ 10^10")
if __name__=="__main__":
    constants()
    path=Path(__file__).with_name('cases.json')
    data=json.loads(path.read_text())
    assert len(data)==6
    for case in data:check(case)
