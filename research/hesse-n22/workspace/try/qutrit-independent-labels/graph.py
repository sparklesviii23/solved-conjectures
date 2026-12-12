"""Gram diagrams on k sampled contacts, averaging all auxiliary labels."""
from itertools import permutations, combinations, combinations_with_replacement, product
from functools import lru_cache as memo
from fractions import Fraction as F
import os,sys
def init(n):
    global N,V,ED,perms,flip
    N=n;V=tuple(range(n));ED=tuple(N*i+j for i in V for j in V if i!=j)
    perms={}
    for k in (0,1,2):
        j=1 if k==0 else 3
        start=int(k!=1)
        perms[k]=[tuple(range(start))+p+q for p in permutations(V[start:j]) for q in permutations(V[j:])]
    flip={}
    for p in set(p for g in perms.values() for p in g):flip[p]=tuple(N*i+j for i in p for j in p)
    for f in (mons,canon,reduce1,charge):f.cache_clear()
def edge(x):return tuple(sorted(x))
def eg(i,j):return (N*i+j,) if i!=j else ()
def star(x):return edge(N*(i%N)+i//N for i in x)
def mon(a,b,x):return a,b,edge(x)
def perm(m,r):
    a,b,x=m;z=flip.get(r)
    if z is None:z=tuple(N*i+j for i in r for j in r)
    return (r[a],r[b],edge(z[i] for i in x)) if a>=0 else (-1,-1,edge(z[i] for i in x))
def tracer(m):
    a,b,x=m
    return ((-1,-1,x),3) if a<0 else (mon(-1,-1,x+eg(b,a)),1)
def conj(m):
    a,b,x=m;return b,a,star(x)
@memo(None)
def canon(k,m):
    r=min(perm(q,t) for t in perms[k] for q in (m,conj(m)))
    return (k,*r)
def using(i):
    r=list(V);r[0],r[i]=r[i],r[0];return tuple(r)
def push(C,key,w):
    if key is not None and w:
        u=C.get(key,0)+w
        if u:C[key]=u
        elif key in C:del C[key]
def occurs(m):
    a,b,x=m;v=[0]*N;w=[0]*N
    for z in x:v[z//N]+=1;w[z%N]+=1
    if b>=0:v[b]+=1;w[a]+=1
    assert v==w,(v,w,m)
    return v
def contract(m,z):
    a,b,x=m
    if a==b==z:return (-1,-1,x)
    if a==z:
        k,=[i for i in x if i//N==z]
        return k%N,b,tuple(i for i in x if i!=k)
    if b==z:
        k,=[i for i in x if i%N==z]
        return a,k//N,tuple(i for i in x if i!=k)
    l,=[i for i in x if i//N==z]
    r,=[i for i in x if i%N==z]
    return mon(a,b,tuple(i for i in x if i not in (l,r))+eg(r//N,l%N))
@memo(None)
def reduce1(k,m):
    a,b,x=m
    if k==0 and (a==0 or b==0):return None,0
    v=occurs(m)
    for i in range(1 if k==0 else 3,N):
        if v[i]==1:
            t,mul=reduce1(k,contract(m,i))
            return t,mul+1
    return canon(k,m),0
def add(C,k,m,w):
    t,p=reduce1(k,m)
    if t is not None:push(C,t,w/3**p)
def cost(C,at,m,w):
    add(C,0,perm(m,using(at)),w)
def emit(C,kind,m,w,al):
    t,z=tracer(m)
    if kind=='T':
        add(C,1,m,w);add(C,1,t,-w*z/3)
        for i,k in enumerate([2,-1,-1]):add(C,2,perm(t,using(i)),k*z*w)
        cost(C,0,m,w);cost(C,0,t,-w*z*al)
    elif kind=='B':
        cost(C,0,t,w*z*(1-2*al));cost(C,0,m,-w)
        cost(C,1,m,w);cost(C,1,t,-w*z*al)
    elif kind=='S':cost(C,0,m,w)
    elif kind=='R':cost(C,0,m,w);cost(C,1,m,-w*al/(1-2*al))
    else:raise ValueError(kind)
@memo(None)
def charge(x):
    v=[0]*N
    for z in x:v[z//N]-=1;v[z%N]+=1
    return tuple(v)
@memo(None)
def mons(d):
    return tuple((x,charge(x)) for h in range(d+1) for x in combinations_with_replacement(ED,h))
def detterms(r,c):
    for p in permutations(range(len(r))):
        s=(-1)**sum(y>x for i,y in enumerate(p) for x in p[i+1:])
        yield s,edge(N*i+c[j] for i,j in zip(r,p) if i!=c[j])
def adj(r,c):
    for s,x in detterms(r,c):yield s,(-1,-1,x)
    for i,a in enumerate(r):
        for j,b in enumerate(c):
            for s,x in detterms(r[:i]+r[i+1:],c[:j]+c[j+1:]):
                yield (-1)**(1+i+j)*s,(b,a,x)
def generator(k,d,limit=1):
    if k=='col':a=[(i,) for i in V];q=1
    elif k=='nor':a=list(combinations(V,2));d-=1;q=-1
    elif k=='sca':a=[()];q=0
    else:raise ValueError(k)
    group={}
    for x,c in mons(d):
        for ii in a:
            key=tuple(y+(q if i in ii else 0) for i,y in enumerate(c))
            if sum(map(abs,key))>(1 if q==1 else 2)*limit:continue
            group.setdefault(key,[]).append((ii,x))
    for key in sorted(group):
        if len(group[key])>=1:yield key,group[key]
def pair(k,a,b):
    ia,ma=a;ib,mb=b;x=ma+star(mb)
    if k=='col':yield 1,mon(ia[0],ib[0],x)
    elif k=='sca':yield 1,mon(-1,-1,x)
    elif k=='nor':
        for s,(i,j,y) in adj(ia,ib):yield s,mon(i,j,x+y)
def rels(d):
    from collections import defaultdict
    for h in (3,4):
        if h>N or d<h:continue
        # generators only on at most five labels, relabeled if necessary
        vec=V[:min(N,5)]
        nodes=[N*i+j for i in vec for j in vec if i!=j]
        D=defaultdict(list)
        for ij in range(d-h+1):
            for x in combinations_with_replacement(nodes,ij):
                c=charge(x)
                if max(c)<=1 and min(c)>=-1:D[c].append(x)
        for r in combinations(vec,h):
            for c in combinations(vec,h):
                if c<r:continue
                ch=tuple((i in r)-(i in c) for i in V)
                z=list(adj(r,c)) if h==3 else [(s,(-1,-1,x)) for s,x in detterms(r,c)]
                for x in D[ch]:
                    yield h,[(s,mon(i,j,x+y)) for s,(i,j,y) in z]
def zeroes(d):
    seen=set()
    for h,l in rels(d):
        for k in ([0,1] if h==3 else [0,1,2]):
            C={}
            for s,M in l:add(C,k,M,F(s))
            if not C:continue
            a=min(C);norm=C[a]
            v=tuple(sorted((q,z/norm) for q,z in C.items()))
            if v in seen:continue
            seen.add(v);yield C
def blocks(d):
    for kind in 'TBSR':
        for k in (['sca'] if kind=='R' else ['col','nor','sca']):
            h=d if kind in 'TS' else min(d,int(os.getenv("B",d)))
            t=3 if kind=='T' else 1 if kind=='S' else 2
            group=[tuple(range(1))+r+q for r in permutations(V[1:t]) for q in permutations(V[t:])]
            for charge1,gen in generator(k,h):
                if charge1!=min(tuple(charge1[g] for g in r) for r in group):continue
                yield kind,k,gen
def qgram(d,alpha):
    for kind,k,gen in blocks(d):
        cols=[]
        for a,b1 in enumerate(gen):
            for j,b2 in enumerate(gen[:a+1]):
                C={}
                for s,g in pair(k,b1,b2):emit(C,kind,g,s*(1+(a!=j)),alpha)
                cols.append(C)
        yield (kind,k),len(gen),cols
def report(n,d):
    init(n)
    from time import perf_counter as clock
    import collections
    u=clock();p=list(qgram(d,1/12))
    ids=set(z for _,_,cols in p for col in cols for z in col)
    print('degree',d,'count',len(p),'sizes',sum(n for _,n,v in p),'max',max(n for _,n,v in p),'cols',sum(len(v) for _,n,v in p),'rows',len(ids),'cats',collections.Counter(z[0] for z in ids),clock()-u,flush=True)
    z=list(zeroes(2*d+1))
    r=set(ids).union(*(set(t) for t in z))
    print('zeros',len(z),'all',len(r),clock()-u,flush=True)
if __name__=='__main__':report(*map(int,sys.argv[1:]))
