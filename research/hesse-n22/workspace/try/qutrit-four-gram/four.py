"""Directed overlap monomials in four unit columns."""
from itertools import permutations, combinations, combinations_with_replacement, product
from functools import lru_cache as memo
from fractions import Fraction as F
import os,sys
V4=tuple(range(4));ED=tuple(4*i+j for i in V4 for j in V4 if i!=j)
P4=tuple(permutations(V4))
S4={0:tuple(r for r in P4 if r[0]==0),1:tuple(r for r in P4 if r[3]==3),2:tuple(r for r in P4 if r[3]==3 and r[0]==0),3:P4}
P4x={r:tuple(4*i+j for i in r for j in r) for r in P4}
def eg(i,j):return (4*i+j,) if i!=j else ()
def edge(x):return tuple(sorted(x))
def star(x):return tuple(sorted(4*(z%4)+z//4 for z in x))
def mon(a,b,x):return (a,b,edge(x))
def perm(m,r):
    a,b,x=m;z=P4x[r]
    return (r[a],r[b],edge(z[i] for i in x)) if a>=0 else (-1,-1,edge(z[i] for i in x))
def tracer(m):
    a,b,x=m
    return ((-1,-1,x),3) if a<0 else (mon(-1,-1,x+eg(b,a)),1)
def conj(m):
    a,b,x=m;return b,a,star(x)
@memo(None)
def canon(k,m):
    a,b,x=m
    if k==0 and (a==0 or b==0):return None
    r=min(perm(q,t) for t in S4[k] for q in (m,conj(m)))
    return (k,*r)
def using(i):
    r=list(V4);r[0],r[i]=r[i],r[0];return tuple(r)
def push(C,key,w):
    if key is not None and w:
        u=C.get(key,0)+w
        if u:C[key]=u
        elif key in C:del C[key]
def cost(C,at,m,w):
    push(C,canon(0,perm(m,using(at))),w)
def emit(C,kind,m,w,al,low,high):
    t,z=tracer(m)
    if kind=='T':
        push(C,canon(1,m),w)
        push(C,canon(1,t),-w*z*F(1,3) if isinstance(al,F) else -w*z/3)
        for i,k in enumerate([2,-1,-1]):push(C,canon(2,perm(t,using(i))),k*z*w)
        cost(C,0,m,w);cost(C,0,t,-w*z*al)
    elif kind=='B':
        cost(C,0,t,w*z*(1-2*al));cost(C,0,m,-w)
        cost(C,1,m,w);cost(C,1,t,-w*z*al)
    elif kind=='S':cost(C,0,m,w)
    elif kind=='R':cost(C,0,m,w);cost(C,1,m,-w*al/(1-2*al))
    elif kind in 'LH':
        y=1 if kind=='L' else -1
        cost(C,0,m,y*w);push(C,canon(3,m),-y*w*(low if y==1 else high))
    else:raise ValueError(kind)
def charge(x):
    v=[0]*4
    for z in x:v[z//4]-=1;v[z%4]+=1
    return tuple(v)
@memo(None)
def mons(d):
    return tuple((x,charge(x)) for h in range(d+1) for x in combinations_with_replacement(ED,h))
def detterms(r,c):
    for p in permutations(range(len(r))):
        s=(-1)**sum(y>x for i,y in enumerate(p) for x in p[i+1:])
        yield s,edge(4*i+c[j] for i,j in zip(r,p) if i!=c[j])
def adj(r,c):
    for s,x in detterms(r,c):yield s,(-1,-1,x)
    for i,a in enumerate(r):
        for j,b in enumerate(c):
            for s,x in detterms(r[:i]+r[i+1:],c[:j]+c[j+1:]):
                yield (-1)**(1+i+j)*s,(b,a,x)
def generator(k,d,limit=1):
    if k=='col':a=[(i,) for i in V4];q=1
    elif k=='nor':a=list(combinations(V4,2));d-=1;q=-1
    elif k=='sca':a=[()];q=0
    else:raise ValueError(k)
    group={}
    for x,c in mons(d):
        for ii in a:
            key=tuple(y+(q if i in ii else 0) for i,y in enumerate(c))
            if sum(map(abs,key))>(1 if q==1 else 2)*limit:continue
            group.setdefault(key,[]).append((ii,x))
    for key in sorted(group):
        if len(group[key])>=1:yield group[key]
def pair(k,a,b):
    ia,ma=a;ib,mb=b;x=ma+star(mb)
    if k=='col':yield 1,mon(ia[0],ib[0],x)
    elif k=='sca':yield 1,mon(-1,-1,x)
    elif k=='nor':
        for s,(i,j,y) in adj(ia,ib):yield s,mon(i,j,x+y)
def rels(d):
    for r in combinations(V4,3):
        for c in combinations(V4,3):
            # charge(G[r,c]) = ind_c - ind_r
            wanted=tuple((i in r)-(i in c) for i in V4)
            for x,ch in mons(d-3):
                if ch!=wanted:continue
                yield 'K',[(s,mon(i,j,x+y)) for s,(i,j,y) in adj(r,c)]
    for x,ch in mons(d-4):
        if any(ch):continue
        yield 'D',[(s,mon(-1,-1,x+y)) for s,y in detterms(V4,V4)]
def zeroes(d,inc):
    seen=set()
    for name,l in rels(d):
        for k in ([0,1] if name=='K' else list(range(3+inc))):
            C={}
            for s,M in l:push(C,canon(k,M),s)
            if not C:continue
            v=tuple(sorted(C.items()));u=tuple((k,-w) for k,w in v)
            if v in seen or u in seen:continue
            seen.add(v);yield C
def blocks4(d,inc,limit=1):
    for kind in ('TBSRLH' if inc else 'TBSR'):
        sl=kind in 'RLH'
        for k in (['sca'] if sl else ['col','nor','sca']):
            h=d if kind in 'TS' else min(d,int(os.getenv("B4",d)))
            for gen in generator(k,h,limit):
                yield kind,k,gen
def qgram(d,inc,alpha,lo,hi):
    for kind,k,gen in blocks4(d,inc):
        cols=[]
        for a,b1 in enumerate(gen):
            for j,b2 in enumerate(gen[:a+1]):
                C={}
                for s,g in pair(k,b1,b2):
                    emit(C,kind,g,s*(1+(a!=j)),alpha,lo,hi)
                cols.append(C)
        yield (kind,k),len(gen),cols
def occurs(m):
    a,b,x=m
    v=[0]*4;w=[0]*4
    for e in x:v[e//4]+=1;w[e%4]+=1
    if b>=0:v[b]+=1;w[a]+=1
    assert v==w,(v,w,m)
    return v
def usable(key,inc):
    k,a,b,x=key
    if k not in (0,3):return []
    y=occurs((a,b,x))
    J=[i for i,z in enumerate(y) if z<2 and (k==3 or i)]
    if not y[0] and k==0 and a<0 and inc:J.append(0)
    return J
def report(d,inc):
    from time import perf_counter as clock
    import collections
    u=clock();p=list(qgram(d,inc,1/12,.4,4))
    ids=set(z for _,_,cols in p for col in cols for z in col)
    print('degree',d,'count',len(p),'sizes',sum(n for _,n,v in p),'max',max(n for _,n,v in p),'cols',sum(len(v) for _,n,v in p),'rows',len(ids),'cats',collections.Counter(z[0] for z in ids),clock()-u,flush=True)
    z=list(zeroes(2*d+1,inc))
    r=set(ids).union(*(set(t) for t in z))
    v=[t for t in r if usable(t,inc)]
    print('zeros',len(z),'all',len(r),'reducible',len(v),'collapsed',sum(len(usable(t,inc)) for t in v),clock()-u,flush=True)
if __name__=='__main__':report(*map(int,sys.argv[1:]))
