"""Trace contractions for terms quadratic in positive qutrit costs.

Each term is a product of traces. P symbols are 0..N-1, A symbols N..2N-1,
and H=2N denotes a fixed test matrix in the ternary balance channel.
Split cycles at each ray projector. A path (i,*u,j) means v_i^* u v_j,
and (-1,*u,-1) means tr(u) canonically rotated.
"""
import os,itertools
from functools import lru_cache as memo
from fractions import Fraction as Q
from collections import defaultdict, Counter
from math import prod
N=int(os.getenv("CONTACTS","6"))
assert 4<=N<=9
H=2*N
A=tuple(range(N,2*N))
LAMBDA=tuple(range(H+1,H+1+N))
ETA=Q(os.getenv("ETA")) if os.getenv("ETA") else None
E=(0,)*N
def exp(*args):return args+(0,)*(N-len(args))
def push(z,d,c=1):
    if not c:return
    for i,w in d.items():
        t=z.get(i,0)+w*c
        if t:z[i]=t
        else:z.pop(i,None)
@memo(None)
def closed(u):
    assert u and min(u)>=N
    t=min(u[j:]+u[:j] for j in range(len(u)))
    return (-1,)+t+(-1,)

@memo(None)
def cycle(u):
    if not u:return 3,()
    ix=[i for i,q in enumerate(u) if q<N]
    if not ix:return 1,(closed(u),)
    t=u+u
    edges=tuple(t[i:j+1] for i,j in zip(ix,ix[1:]+[len(u)+ix[0]]))
    return 1,edges

@memo(None)
def norm(g):
    out=[]
    for e in g:
        i,j=e[0],e[-1]
        if i<0:
            out.append(closed(e[1:-1]));continue
        if len(e)==2:
            if i==j:continue
        elif A[i]==e[1] or A[j]==e[-2]:return None
        out.append(e)
    return tuple(sorted(out))

@memo(None)
def remap(g,p):
    r=p+tuple(a+N for a in p)+(H,)+tuple(LAMBDA[i] for i in p)+(-1,)
    return norm(tuple(tuple(r[i] for i in v) for v in g))

@memo(None)
def conjugate(g):
    return norm(tuple(v[::-1] for v in g))
@memo(None)
def rotations(k,groups):
    # groups are unpinned labels bucketed by invariant signatures
    L=(0,3,3)[k]
    front=[()] if not L else list(itertools.permutations(range(3))) if k==1 else [(0,1,2),(0,2,1)]
    start=L
    perms=[]
    for h in groups:
        perms.append(list(itertools.permutations(range(start,start+len(h)))))
        start+=len(h)
    out=[]
    for ys in itertools.product(front,*perms):
        p=list(range(N))
        p[:L]=ys[0]
        for h,a in zip(groups,ys[1:]):
            for x,y in zip(h,a):p[x]=y
        # fill unused positions for a genuine permutation
        left=sorted(set(range(L,N)).difference(*groups))
        for i,j in enumerate(left):p[j]=start+i
        out.append(tuple(p))
    return out

@memo(None)
def stats(g):
    rays=[0]*N
    costs=[0]*N
    for v in g:
        if v[0]>=0:rays[v[0]]+=1
        for a in v[1:-1]:
            if a!=H:costs[a-N if a<H else a-H-1]+=1
    return tuple(rays),tuple(costs)
def move(e,p):
    z=[0]*N
    for i,a in enumerate(e):z[p[i]]+=a
    return tuple(z)
@memo(None)
def compact(k,e,g):
    r,a=stats(g)
    L=(0,3,3)[k]
    groups=defaultdict(list)
    for i in range(L,N):
        if r[i] or a[i] or e[i]:groups[(a[i],e[i],r[i])].append(i)
    order=tuple(tuple(groups[w]) for w in sorted(groups,reverse=True))
    x=min((move(e,p),remap(h,p)) for p in rotations(k,order) for h in (g,conjugate(g)))
    return (k,*x)
@memo(None)
def reduce(k,e,g):
    if g is None:return {}
    if os.getenv('CAYLEY','1')=='1':
        # A_i^2=s_i A_i - h_i(s_i-h_i)(I-P_i); at most two costs occur.
        for n,v in enumerate(g):
            if len(v)==4 and N<=v[1]<H and v[1]==v[2]:
                i=v[1]-N
                t=g[:n]+g[n+1:]
                s,h=closed((A[i],)),closed((LAMBDA[i],))
                out={}
                def term(paths,a):
                    push(out,reduce(k,e,norm(t+paths)),a)
                term((s,(v[0],A[i],v[-1])),1)
                for c,z in [(-1,s),(1,h)]:
                    if v[0]==-1:
                        term((h,z),2*c)
                    else:
                        term((h,z,(v[0],v[-1])),c)
                        term((h,z,(v[0],i),(i,v[-1])),-c)
                return out
    r,a=stats(g)
    L=(0,3,3)[k]
    used=tuple(i for i in range(N) if i<L or r[i] or a[i] or e[i])
    z=next((i for i in used if i>=L and e[i]==1 and r[i]<=1 and not a[i]),None)
    if z is None:
        z=next((i for i in used if i>=L and e[i]==1 and not r[i] and a[i]==1 and (-1,A[i],-1) in g),None)
    if z is None and ETA is not None:
        z=next((i for i in used if i>=L and e[i]==1 and not r[i] and a[i]==1 and (-1,LAMBDA[i],-1) in g),None)
    if z is None:return {compact(k,e,g):Q(1)}
    free=N-len(used)+1
    y=list(e);y[z]=0;y=tuple(y)
    if not r[z]:
        mult=9
        new=g
        if a[z]:
            if (-1,A[z],-1) in g:new=tuple(v for v in g if v!=(-1,A[z],-1))
            else:
                assert ETA is not None
                mult*=ETA
                new=tuple(v for v in g if v!=(-1,LAMBDA[z],-1))
    else:
        mult=3
        i=next(v for v in g if v[0]==z)
        j=next(v for v in g if v[-1]==z)
        a0=[v for v in g if z not in (v[0],v[-1])]
        if i==j:a0.append(closed(i[1:-1]))
        else:a0.append(j[:-1]+i[1:])
        new=norm(tuple(a0))
    out={}
    push(out,reduce(k,y,new),Q(mult,free))
    for j in used:
        if j==z:continue
        p=list(range(N));p[z]=j;p=tuple(p)
        push(out,reduce(k,move(e,p),remap(g,p)),Q(-1,free))
    return out

def evaluate(k,e,traces,edges=()):
    g=edges;z=1
    for w in traces:
        c,u=cycle(w)
        g+=u;z*=c
    d=reduce(k,e,norm(g))
    return d if z==1 else {i:v*z for i,v in d.items()}
