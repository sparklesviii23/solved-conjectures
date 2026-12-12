"""Symmetric contractions for weighted qutrit columns.

w_i w_i* = 2 a_i P_i, sum_i w_i w_i* = 2I.
A closed edge a->b is <w_a,w_b>. The ordered pair at the front
stands for w_a w_b* or I if a=b=-1. Products have neutral phases.
"""
import os,itertools
from functools import lru_cache as memo
from fractions import Fraction as Q
N=int(os.environ.get('CONTACTS','6'))
support=(1,3,3)
def canon(a,b,x):return a,b,tuple(sorted(x))
I=canon(-1,-1,())
def rev(x):return tuple((j,i) for i,j in x)
def star(m):
    a,b,x=m
    return canon(b,a,rev(x))
def trace(m):
    a,b,x=m
    return (3,m) if a==-1 else (1,canon(-1,-1,x+((b,a),)))
def change(m,p):
    a,b,x=m
    return canon(p[a],p[b],((p[i],p[j]) for i,j in x))
def relabel(m,j,k):
    p=list(range(N))+[-1]
    p[j],p[k]=k,j
    return change(m,p)
def push(t,d,c):
    for k,b in d.items():
        a=t.get(k,0)+b*c
        if a:t[k]=a
        else:t.pop(k,None)
def counts(m):
    a,b,x=m
    c=[0]*N
    if b>=0:c[b]+=1
    for i,j in x:c[i]+=1
    return c
@memo(None)
def orbits(k,used):
    l=support[k]
    front=[(0,)] if k==0 else (list(itertools.permutations(range(3))) if k==1 else [(0,1,2),(0,2,1)])
    out=[]
    for f in front:
        for q in itertools.permutations(range(l,l+len(used))):
            p=list(range(N))+[-1];p[:l]=f
            for i,j in zip(used,q):p[i]=j
            out.append(p)
    return out
@memo(None)
def image(k,m):
    a,b,x=m
    if k==0 and 0 in (a,b):return {}
    c=counts(m)
    l=support[k]
    used=tuple(i for i in range(l,N) if c[i])
    if not any(c[i]==1 for i in used):
        best=min(change(t,p) for p in orbits(k,used) for t in (m,star(m)))
        return {(k,*best):Q(1)}
    z=next(i for i in used if c[i]==1)
    # Sum over z after conditioning on all other used and distinguished labels.
    free=N-l-len(used)+1
    ans={}
    other=tuple(i for i in range(l))+tuple(i for i in used if i!=z)
    if a==b==z:
        term=canon(-1,-1,x);mult=2
    elif (z,z) in x:
        term=canon(a,b,(w for w in x if w!=(z,z)));mult=6
    else:
        v=next((i for i,j in x if j==z),None)
        w=next((j for i,j in x if i==z),None)
        y=[e for e in x if z not in e]
        if a==z:term=canon(w,b,y)
        elif b==z:term=canon(a,v,y)
        else:term=canon(a,b,y+[(v,w)])
        mult=2
    push(ans,image(k,term),Q(mult,free))
    for j in other:
        p=list(range(N))+[-1];p[z]=j
        push(ans,image(k,change(m,p)),Q(-1,free))
    return ans
@memo(None)
def emit(mode,m,al):
    d={}
    t,H=trace(m)
    def add(k,g,c):push(d,image(k,g),c)
    if mode=='S':add(0,m,1)
    if mode=='R':
        assert m[0]==-1
        add(0,m,1)
        add(0,relabel(m,0,1),-al/(1-2*al))
    if mode=='B':
        add(0,relabel(m,0,1),1)
        add(0,m,-1)
        add(0,H,(1-2*al)*t)
        add(0,relabel(H,0,1),-al*t)
    if mode=='T':
        add(0,m,1)
        add(0,H,-al*t)
        add(1,m,1)
        add(1,H,Q(-t,3))
        add(2,H,2*t)
        add(2,relabel(H,0,1),-t)
        add(2,relabel(H,0,2),-t)
    return d
def degree(m):return len(m[2])+int(m[0]>=0)
def productrows(kind,u,v):
    a,x=u;b,y=v
    E=x+rev(y)
    if kind=='s':
        yield 1,canon(-1,-1,E)
    elif kind=='v':
        yield 1,canon(a,b,E)
    elif kind=='n':
        i,j=a;k,l=b
        yield 1,canon(-1,-1,E+((i,k),(j,l)))
        yield -1,canon(-1,-1,E+((i,l),(j,k)))
        yield -1,canon(k,i,E+((j,l),))
        yield -1,canon(l,j,E+((i,k),))
        yield 1,canon(k,j,E+((i,l),))
        yield 1,canon(l,i,E+((j,k),))
    else:raise KeyError(kind)
def scatter(kind,u,v,mode,alpha,c=1):
    r={}
    for s,w in productrows(kind,u,v):
        push(r,emit(mode,w,alpha),s*c)
    return r
