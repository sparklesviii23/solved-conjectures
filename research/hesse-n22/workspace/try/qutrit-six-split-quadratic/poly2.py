"""Positive maps and conditional loss products in the mixed word algebra."""
from words2 import *
import numpy as np
from itertools import product, permutations, combinations, combinations_with_replacement
from math import comb
import sys
al=(1-Q(os.getenv("VIS",".79313")))/3
@memo(None)
def path(w):
    # trace of product of operators, permitting |i><j| atoms
    if not any(isinstance(i,tuple) for i in w):return cycle(w)
    p=tuple((a,a) if isinstance(a,int) and a<N else a for a in w)
    ix=[i for i,v in enumerate(p) if isinstance(v,tuple)]
    y=p+p
    return 1,tuple((y[i][1],)+y[i+1:j]+(y[j][0],) for i,j in zip(ix,ix[1:]+[len(w)+ix[0]]))
def collect(k,e,traces=(),edges=(),scale=1,out=None):
    if out is None:out={}
    if not scale:return out
    for w in traces:
        c,u=path(w)
        edges+=u
        scale*=c
    push(out,reduce(k,e,norm(edges)),scale)
    return out

@memo(None)
def clause(mode,i,j,e,mat,edges):
    d={}
    def cost(i,q):collect(0,e,((A[i],)+mat,),edges,q,d)
    def score(i,q):collect(0,e,((A[i],),mat),edges,q,d)
    def iso(i,q):collect(0,e,((LAMBDA[i],),mat),edges,q,d)
    def plane(i,label,q):
        collect(0,e,((label,),mat),edges,q,d)
        collect(0,e,((label,),(i,)+mat),edges,-q,d)
    if mode=='S':cost(i,1)
    if mode=='+':
        cost(i,1);plane(i,LAMBDA[i],-1)
    if mode=='-':
        cost(i,-1);plane(i,A[i],1);plane(i,LAMBDA[i],-1)
    if mode=='h':iso(i,1)
    if mode=='b':score(i,1);iso(i,-2)
    if mode=='R':
        score(i,1);score(j,-al/(1-2*al))
    if mode=='B':
        cost(j,1);cost(i,-1)
        score(i,1-2*al);score(j,-al)
    if mode=='T':
        cost(i,1);score(i,-al)
        collect(1,e,((H,)+mat,),edges,1,d)
        collect(1,e,((H,),mat),edges,Q(-1,3),d)
        for k in range(3):
            p=list(range(N))
            p[0],p[k]=p[k],p[0]
            p=tuple(p)
            t,h=path(mat)
            g=norm(edges+h)
            if g is not None:push(d,reduce(2,move(e,p),remap(g,p)),t*(2 if k==i else -1))
    return d

def reps(n,d,kind,charge=2):
    vals=range(n)
    seeds=[]
    if kind=='s':seeds=[((),0)]
    elif kind=='v':seeds=[((i,),1) for i in vals]
    elif kind=='p':seeds=[((),0)]+[((i,j),2) for i,j in product(vals,repeat=2)]
    else:raise ValueError(kind)
    g=defaultdict(list)
    for h in range(d//2+1):
        for edges in combinations_with_replacement(permutations(vals,2),h):
            x=[0]*n
            for i,j in edges:x[i]-=1;x[j]+=1
            for m,r in seeds:
                if r+2*h>d:continue
                q=x.copy()
                if m:q[m[0]]+=1
                if len(m)==2:q[m[1]]-=1
                if sum(abs(z) for z in q)>charge:continue
                g[tuple(q)].append((m,edges))
    return g

def conj(e):return tuple(q[::-1] for q in e)
def kraus(x,y,r,kind):
    a,e=x;b,f=y
    g=e+conj(f)
    if isinstance(r,tuple):
        md,i=r
        # The two scalar multipliers and the two rank-one parts.
        a0=closed((A[i],))
        h0=closed((LAMBDA[i],))
        if md in "hb":
            for w,m,f in kraus(x,y,-1,kind):
                if md=="b":yield w,m,f+(a0,)
                yield w*(1 if md=="h" else -2),m,f+(h0,)
            return
        assert kind=="p" and md in "+-"
        yield from kraus(x,y,i if md=="+" else -i-2,kind)
        left=(a,) if a else ()
        right=(b[::-1],) if b else ()
        yield -1,left+right,g+(h0,)
        yield 1,left+(i,)+right,g+(h0,)
        return
    if kind=='p':
        core=(a,) if a else ()
        other=(b[::-1],) if b else ()
        if r>=0:
            yield 1,core+(A[r],)+other,g
        elif r==-1:yield 1,core+other,g
        else:
            c=-r-2
            yield 1,core+other,g+(closed((A[c],)),)
            yield -1,core+(c,)+other,g+(closed((A[c],)),)
            yield -1,core+(A[c],)+other,g
    else:
        if r>=0:g+=(closed((A[r],)),)
        yield 1,((a[0],b[0]),) if a else (),g

def cp(n,d,md,r,kind,e,charge=2,minimum=1):
    for q,rows in reps(n,d,kind,charge).items():
        if len(rows)<minimum:continue
        cols=[]
        for i,x in enumerate(rows):
            for j,y in enumerate(rows[:i+1]):
                out={}
                for c,m,g in kraus(x,y,r,kind):
                    push(out,clause(md,0,1,e,m,tuple(sorted(g))),c*(1+(i!=j)))
                cols.append(out)
        if any(cols):yield ('cp',n,md,r,kind,e,q),len(rows),cols

def centers(n=3):
    return [exp(*x) for x in product((0,1),repeat=n) if any(x) and ''.join(map(str,x)) in os.getenv('MASK','111,110,100').split(',')]

def library(n,D):
    charge=int(os.getenv("CHARGE",2))
    minlen=int(os.getenv("MINLEN",1))
    for mode in os.getenv("OPS","SBT"):
        for e in centers(n):
            for h in os.getenv("KINDS",'vp'):
                for j in range(n):
                    if os.getenv("SPLIT","1")=="1":
                        for u in os.getenv("TAGS","+-hb"):
                            if u in "+-" and h!="p":continue
                            yield from cp(n,D,mode,(u,j),h,e,charge,minlen)
                        continue
                    if h=='p':
                        yield from cp(n,D,mode,j,h,e,charge,minlen)
                        if os.getenv("COMPL"):yield from cp(n,D,mode,-j-2,h,e,charge,minlen)
                    else:
                        yield from cp(n,D,mode,j,h,e,charge,minlen)
