"""Exact contraction of unit-ray words retaining independent weight monomials."""
from words import *
Z=(0,)*N
def pad(e):return tuple(e)+(0,)*(N-len(e))
def move(e,p):
    d=[0]*N
    for i,c in enumerate(e):d[p[i]]+=c
    return tuple(d)
def unit(m):
    a,b,x=m
    return a,b,tuple((i,j) for i,j in x if i!=j)
@memo(None)
def rank3(m):
    # Scalar triangle times a scalar with neutral charges on at most three vertices.
    a,b,x=m
    if a!=-1 or len(x)<3:return None
    h=sorted({i for i,j in x})
    if len(h)!=3:return None
    u,v,w=h
    tri=((u,v),(v,w),(w,u))
    if x.count((u,v))==x.count((v,u)):return None
    y=list(x)
    if x.count((u,v))<x.count((v,u)):
        y=list(rev(x))
        if not all(t in y for t in tri):return None
    for t in tri:y.remove(t)
    y=tuple(y)
    same=sorted(y)==sorted(rev(y))
    terms=[]
    def add(a,b,z,c):terms.append((canon(a,b,y+tuple(z)),c))
    if not same:add(-1,-1,rev(tri),-1)
    add(-1,-1,(),-1)
    for i,j,k in ((u,v,w),(v,w,u),(w,u,v)):
        t=[(j,k),(k,j)]
        add(-1,-1,t,1)
        add(i,i,(),1)
        add(i,i,t,-1)
    for i,j,k in itertools.permutations(h):
        add(i,j,[(i,k),(k,j)],1)
        add(i,j,[(i,j)],-1)
    return terms,2 if same else 1
@memo(None)
def reduced(k,e,m):
    a,b,x=m
    if k==0 and 0 in (a,b):return {}
    c=counts(m)
    l=support[k]
    used=tuple(i for i in range(l,N) if e[i] or c[i])
    z=next((i for i in used if e[i]==1 and c[i]<=1),None)
    if z is None:
        if k!=2:
            relation=rank3(m)
            if relation:
                out={}
                terms,d=relation
                for n,t in terms:push(out,reduced(k,e,n),Q(t,d))
                return out
        best=min((move(e,p),*change(t,p)) for p in orbits(k,used) for t in (m,star(m)))
        return {(k,*best):Q(1)}
    free=N-l-len(used)+1
    ans={}
    other=tuple(i for i in range(l))+tuple(i for i in used if i!=z)
    if c[z]==0:term=m;mult=9
    elif a==b==z:term=canon(-1,-1,x);mult=3
    else:
        v=next((i for i,j in x if j==z),None)
        w=next((j for i,j in x if i==z),None)
        y=[t for t in x if z not in t]
        if a==z:term=canon(w,b,y)
        elif b==z:term=canon(a,v,y)
        else:term=unit(canon(a,b,y+[(v,w)]))
        mult=3
    q=list(e);q[z]=0;q=tuple(q)
    push(ans,reduced(k,q,term),Q(mult,free))
    for j in other:
        p=list(range(N))+[-1];p[z]=j
        push(ans,reduced(k,move(e,p),unit(change(m,p))),Q(-1,free))
    return ans
@memo(None)
def op(mode,i,j,m,e,al):
    d={}
    t,H=trace(m)
    H=unit(H)
    def add(k,g,mark,c):
        if mark==0:push(d,reduced(k,e,g),c)
        else:
            p=list(range(N))+[-1];p[0],p[mark]=mark,0
            push(d,reduced(k,move(e,p),change(g,p)),c)
    if mode=='S':add(0,m,i,1)
    if mode=='R':
        assert m[0]==-1
        add(0,m,i,1)
        add(0,m,j,-al/(1-2*al))
    if mode=='B':
        add(0,m,j,1)
        add(0,m,i,-1)
        add(0,H,i,(1-2*al)*t)
        add(0,H,j,-al*t)
    if mode=='T':
        add(0,m,i,1)
        add(0,H,i,-al*t)
        add(1,m,0,1)
        add(1,H,0,Q(-t,3))
        for r in range(3):add(2,H,r,t*(2 if i==r else -1))
    return d
def operation(mode,i,j,m,e,al):return op(mode,i,j,unit(m),pad(e),al)
