"""Independent finite-field spot checks of all angular expansions, including j=k."""
from pathlib import Path
import sys
from functools import cache
from math import prod
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
# p = 1 mod 4, so both choices of i can be represented as scalars.
p=65537
i=256
assert i*i%p==p-1
def inv(a): return pow(a,-1,p)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%p
def vector(t):
    # Stereographic projection from five affine coordinates to the real 5-sphere
    r=sum(x*x for x in t)
    z=[2*x for x in t]+[1-r]
    return [[(a+s*i*b)*inv(1+r)%p for a,b in zip(z[::2],z[1::2])] for s in (1,-1)]
def overlap(a,b):return dot(a[1],b[0])
def check(file):
    rows=replay.read(file)["harmonic"]
    tasks={(mode,m,n,a,b,k) for mode,m,n,_,basis,_ in rows for (_,a),(_,b),k in product(basis,basis,(1,2))}
    for t in (0,1,2):
        v=[vector(a) for a in ((-3,1,0,1,4),(1,2,-2,3,t),(3,2,-5,t,-3))]
        if t==2:v[1]=v[0]
        G=[[overlap(a,b) for b in v] for a in v]
        assert all(G[j][j]==1 for j in range(3))
        w=[[[ (x-G[0][j]*y)%p for x,y in zip(V[0],v[0][0])],
            [ (x-G[j][0]*y)%p for x,y in zip(V[1],v[0][1])]] for j,V in enumerate(v)]
        A=vector((1,2,t,1,-1))
        z=[[ (x-overlap(v[0],A)*y)%p for x,y in zip(A[0],v[0][0])],
           [ (x-overlap(A,v[0])*y)%p for x,y in zip(A[1],v[0][1])]]
        assert overlap(v[0],z)==0
        s=overlap(z,z)
        @cache
        def term(a,b,x):
            return ((s if a==-1 else overlap(z,v[a])*overlap(v[b],z))*prod(G[e//4][e%4] for e in x))%p
        def direct(mode,m,n,j,k):
            g=overlap(w[j],w[k])
            u=g*overlap(w[k],w[j])%p
            h=overlap(w[j],w[j])*overlap(w[k],w[k])%p
            pref=(g if m>=n else overlap(w[k],w[j]))**abs(m-n)
            if min(m,n)==1:pref*=(2+abs(m-n))*u-(1+abs(m-n))*h
            if min(m,n)==2:pref*=6*u*u-6*u*h+h*h
            power=m-n-int(mode!='s')
            a,b=(j,k) if power>=0 else (k,j)
            pref*=pow(G[0][a]*G[b][0],abs(power),p)
            val=overlap(z,w[j])*overlap(w[k],z)
            return pref*{'s':s,'v':val,'c':s*overlap(w[k],w[j])-val}[mode]%p
        for key in sorted(tasks):
            mode,m,n,a,b,k=key
            factor=pow(2*G[0][1]*G[1][0]-1,a,p)*pow(2*G[0][k]*G[k][0]-1,b,p)
            ref=factor*(direct(mode,m,n,1,k)+direct(mode,m,n,k,1))%p
            actual=sum(c*term(q,r,x) for q,r,x,c in replay.spherical(*key))%p
            assert actual==ref,(key,actual,ref)
        print("sample",t,"expansions",len(tasks),"including diagonal",sum(key[-1]==1 for key in tasks))
    print("PASS")
if __name__=="__main__":check(sys.argv[1])
