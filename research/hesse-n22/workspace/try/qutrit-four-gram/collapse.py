"""Contract a label occurring at most once against the identity resolution."""
from moment3 import *
import four
def raw_contract(m,z):
    a,b,x=m
    if a==b==z:
        assert all(i//4!=z and i%4!=z for i in x)
        return (-1,-1,x)
    if a==z:
        k,=[i for i in x if i//4==z]
        return k%4,b,tuple(i for i in x if i!=k)
    if b==z:
        k,=[i for i in x if i%4==z]
        return a,k//4,tuple(i for i in x if i!=k)
    l,=[i for i in x if i//4==z]
    r,=[i for i in x if i%4==z]
    return a,b,tuple(i for i in x if i not in (l,r))+four.eg(r//4,l%4)
def sub(m,z,j):
    a,b,x=m
    v=tuple(i if i!=z else j for i in four.V4)
    return (v[a] if a>=0 else -1,v[b] if b>=0 else -1,tuple(4*v[i//4]+v[i%4] for i in x if v[i//4]!=v[i%4]))
def convert(m,v):
    a,b,x=m
    g=one
    for i in x:g=g*G[v[i//4],v[i%4]]
    if a<0:return I*((g+g.star())*F(1,2))
    return (outer(v[a],v[b])*g+outer(v[b],v[a])*g.star())*F(1,2)
def contract(key,z):
    k,a,b,x=key;m=(a,b,x)
    jlist=tuple(i for i in four.V4 if i!=z);v={j:i for i,j in enumerate(jlist)}
    count=four.occurs(m)[z];assert count<2
    new0=k==0 and z==0
    if new0:assert a<0 and count==0
    j=3 if k==3 or new0 else v[0]
    yield UVW,j,convert(raw_contract(m,z) if count else m,v)*(3 if count else 9)
    for i,f in zip(jlist,[U,V,W]):
        yield add(UVW,f),v[i] if new0 else j,convert(sub(m,z,i),v)*(-1)
