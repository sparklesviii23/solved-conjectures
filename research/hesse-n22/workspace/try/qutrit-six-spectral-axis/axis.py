"""Symmetric contractions with a distinguished cost and orthogonal penalty axis N.

Coordinates are u_i = 2 a_i. Operators sum to 2 I. In a local word 't'
denotes the distinguished slot even when it is absent from the word.
"""
from contract import *
import together as old
import algebra as alg
from together import four,sdp,solver
import sys,time,numpy as np
from collections import Counter
env=os.getenv
R=Q(env("R","1"))
assert Q(1,2)<=R<=1
a=Q(env("A",".7"))
A=2*a
L=2*Q(env('L',str(max(0,3-(N-1)*a))))
B=2*Q(env('H',str(a)))
band=env("K")
K=2*Q(band) if band else A
fix=Q(env("FIX",0))
alpha=(1-Q(env("VIS",".79313")))/3
@memo(None)
def orbits_mark(k,used,t):
    l=support[k]
    front=[(0,)] if k==0 else (list(itertools.permutations(range(3))) if k==1 else [(0,1,2),(0,2,1)])
    out=[]
    free=list(range(l+int(t>=l),l+int(t>=l)+len(used)))
    for f in front:
        for q in itertools.permutations(free):
            p=list(range(N+1))+[-1];p[:l]=f
            if t>=l:p[t]=l
            for i,j in zip(used,q):p[i]=j
            out.append(p)
    return out

@memo(None)
def red(k,e,m,t):
    a0,b,x=m
    l=support[k]
    if any((i==N and j==t) or (i==t and j==N) for i,j in x):return {}
    if k==0 and 0 in (a0,b):return {}
    if k==0 and t==0 and a0>=0:
        # A_* = (1-r)(I-P_*)+(2r-1)Z
        u,v=1-R,2*R-1
        H={}
        if u:
            push(H,red(k,e,unit(canon(-1,-1,x+((b,a0),))),t),u)
            push(H,red(k,e,unit(canon(-1,-1,x+((b,t),(t,a0)))),t),-u)
        if v:
            push(H,red(k,e,unit(canon(-1,-1,x+((b,N),(N,a0)))),t),v)
        return H
    if (e[t] and not band) or (fix and any(e)):
        p=list(e)
        q=A**p[t];p[t]=0
        if fix:q*=fix**sum(p);p=list(Z)
        return {k1:v*q for k1,v in red(k,tuple(p),m,t).items()}
    c=[0]*(N+1)
    if b>=0:c[b]+=1
    for i,j in x:c[i]+=1
    used=tuple(i for i in range(l,N) if i!=t and (e[i] or c[i]))
    z=next((i for i in used if (e[i]==1 or fix) and c[i]<=1),None)
    if z is None:
        if k!=2 and (k!=0 or t!=0):
            relation=rank3(m)
            if relation:
                out={}
                terms,d=relation
                for n,h in terms:push(out,red(k,e,n,t),Q(h,d))
                return out
        best=min((p[t],move(e,p),*change(y,p)) for p in orbits_mark(k,used,t) for y in (m,star(m)))
        return {(k,*best):Q(1)}
    ans={}
    other=tuple(i for i in range(l))+tuple(i for i in used if i!=z)+((t,) if t>=l else ())
    free=(N-len(other))*(fix or 1)
    if c[z]==0:term=m;mult=6
    elif a0==b==z:term=canon(-1,-1,x);mult=2
    else:
        v=next((i for i,j in x if j==z),None)
        w=next((j for i,j in x if i==z),None)
        y=[q for q in x if z not in q]
        if a0==z:term=canon(w,b,y)
        elif b==z:term=canon(a0,v,y)
        else:term=unit(canon(a0,b,y+[(v,w)]))
        mult=2
    q=list(e);q[z]=0;q=tuple(q)
    push(ans,red(k,q,term,t),Q(mult,free))
    for j in other:
        p=list(range(N+1))+[-1];p[z]=j
        ej=list(move(q,p));ej[j]+=1
        push(ans,red(k,tuple(ej),unit(change(m,p)),t),Q(-1,free))
    return ans

@memo(None)
def op0(mode,i,j,m,e,t):
    d={}
    s,H=trace(m);H=unit(H)
    def add(k,g,mark,c):
        if mark==0:push(d,red(k,e,g,t),c)
        else:
            p=list(range(N+1))+[-1];p[0],p[mark]=mark,0
            push(d,red(k,move(e,p),change(g,p),p[t]),c)
    if mode=='S':add(0,m,i,1)
    if mode=='R':
        assert m[0]==-1
        add(0,m,i,1);add(0,m,j,-alpha/(1-2*alpha))
    if mode=='B':
        add(0,m,j,1);add(0,m,i,-1)
        add(0,H,i,(1-2*alpha)*s);add(0,H,j,-alpha*s)
    if mode=='T':
        add(0,m,i,1);add(0,H,i,-alpha*s)
        add(1,m,0,1);add(1,H,0,Q(-s,3))
        for r in range(3):add(2,H,r,s*(2 if i==r else -1))
    return d

@memo(None)
def factors(e,t,r):
    # Three slot degree-one Bernstein range, optionally elevated at slots.
    p={Z:Q(1)}
    for j,x in enumerate(e):
        if j==t and not band:continue
        top=A if j==t else B;low=K if j==t else L
        for bit in x:
            m={}
            for q,v in p.items():
                k=list(q);k[j]+=1;k=tuple(k)
                if bit==0:push(m,{q:top,k:-1},v)
                elif bit==1:push(m,{q:-low,k:1},v)
                else:push(m,{k:1},v)
            p=m
    return p
def facs(t,i,j,md):
    if fix:return [{Z:Q(1)}]
    if md=='u':return [{pad(tuple(int(k!=t) for k in range(3))):Q(1)}]
    theta=[((0,),(1,)) if k!=t or band else ((),) for k in range(3)]
    def emit():
        yield from itertools.product(*theta)
        if md=='2':
            for h in range(3):
                if h==t and not band:continue
                d=theta.copy();d[h]=((0,0),(0,1),(1,1))
                yield from itertools.product(*d)
        if md=='only':
            for h in range(3):
                if h==t and not band:continue
                d=theta.copy();d[h]=((2,2),)
                yield from itertools.product(*d)
    return [factors(e,t,0) for e in emit()]
def triples(D):
    md=env('MD','1')
    for t,col in [(2,(0,0,1)),(N-1,(0,0,0))]:
        for mode,i,j in alg.orbits(col):
            F=facs(t,i,j,md)
            if mode not in env('TYPES','TBSR'):continue
            for ib,(sz,A1) in enumerate(alg.atable(D,mode=='R')):
                if sz<int(env("MIN",1)):continue
                sets=[[] for w in F]
                for H in A1:
                    words=list(old.words(H))
                    local={}
                    for r,w in enumerate(F):
                        p={}
                        for e,b in w.items():
                            if e not in local:
                                d={}
                                for c,y in words:push(d,op0(mode,i,j,unit(y),e,t),c)
                                local[e]=d
                            push(p,local[e],b)
                        sets[r].append(p)
                for r,o in enumerate(sets):yield ('tr',t,mode,i,j,ib,r),sz,o
def decode(m):
    a,b,x=m
    return unit(canon(a,b,tuple(divmod(int(e),4) for e in x)))
def signed(d):
    if d:
        seen=set()
        for name,l in four.rels(2*d+1):
            for k in ([0,1] if name=='K' else [0,1,2]):
                for t in (0,1,2,3,N-1):
                    C={}
                    for c,M in l:push(C,red(k,pad((1,)*4),decode(M),t),c)
                    if not C:continue
                    n=tuple(sorted(C.items()));u=tuple((key,-w) for key,w in n)
                    if n in seen or u in seen:continue
                    seen.add(n)
                    yield ('zero',),0,[C]
        print('zeros',len(seen),flush=True)
    C=dict(red(0,Z,I,0))
    if env("OBJECT"):
        push(C,red(0,Z,I,N-1),Q(env("OBJECT")))
    yield ('target',),0,[C]
def quartets(d):
    for mode,key,g in four.blocks4(d,0):
        if mode not in env('QTYPES','TBSR'):continue
        for t in dict(T=(0,1,3,N-1),B=(0,1,2,N-1),S=(0,1,N-1),R=(0,1,2,N-1))[mode]:
            if len(g)<int(env("QMIN",1)):continue
            cols=[]
            for a,x in enumerate(g):
                for b,y in enumerate(g[:a+1]):
                    C={}
                    for c,M in four.pair(key,x,y):
                        push(C,op0(mode,0,1,decode(M),pad((1,)*4),t),c*(1+(a!=b)))
                    cols.append(C)
            yield ('quartet',mode,key,t),len(g),cols
def blocks(d,D):
    yield from signed(d)
    if d:yield from quartets(d)
    if D:yield from triples(D)
def run(d,D):
    data=blocks(d,D)
    if env('COUNT'):
        p=sdp.wt.assemble(data)
        print('dims',p[0].shape,p[1].shape,p[1].nnz,Counter(k[0] for k in p[-1]))
        return
    P=sdp.wt.info(data)
    solver.solve([P],int(env('IT',45)),float(env('TOL',2.e-8)))

base=blocks

def axis_triples(D):
    t=2
    for mode,i,j in alg.orbits((0,0,1)):
        F=facs(t,i,j,env('AMD','1'))
        if mode not in env('TYPES','TBSR'):continue
        for ib,(sz,A1) in enumerate(alg.atable(D,mode=='R')):
            if sz<int(env("MIN",1)):continue
            groups=[[] for _ in F]
            for H in A1:
                words=[(c,change(unit(y),[0,1,N,-1])) for c,y in old.words(H)]
                local={}
                for r,w in enumerate(F):
                    p={}
                    for e,b in w.items():
                        if e not in local:
                            d={}
                            for c,y in words:push(d,op0(mode,i,j,y,e,t),c)
                            local[e]=d
                        push(p,local[e],b)
                    groups[r].append(p)
            for r,o in enumerate(groups):yield ('alt',t,mode,i,j,ib,r),sz,o

def axis4(d):
    # The first three slots are the assigned labels, the fourth is the penalty axis.
    for t,col in [(2,(0,0,1)),(N-1,(0,0,0))]:
        for mode,i,j in alg.orbits(col):
            if mode not in env('AKINDS','TBSR'):continue
            for key in ('sca',) if mode=='R' else ('col','nor','sca'):
                for g in four.generator(key,d):
                    g=[(a,b) for a,b in g if t!=2 or 11 not in b and 14 not in b]
                    if len(g)<int(env("QMIN",1)):continue
                    cols=[]
                    for a,x in enumerate(g):
                        for b,y in enumerate(g[:a+1]):
                            C={}
                            for c,M in four.pair(key,x,y):
                                word=change(decode(M),[0,1,2,N,-1])
                                push(C,op0(mode,i,j,word,pad((1,1,1)),t),c*(1+(a!=b)))
                            cols.append(C)
                    yield ('axis4',mode,key,t,i,j),len(g),cols

def axis_zero(d):
    seen=set()
    for name,l in four.rels(2*d+1):
        for k in ([0,1] if name=='K' else [0,1,2]):
            for t in (0,1,2,N-1):
                C={}
                for c,W in l:
                    word=change(decode(W),[0,1,2,N,-1])
                    push(C,red(k,pad((1,1,1)),word,t),c)
                if not C:continue
                n=tuple(sorted(C.items()));u=tuple((key,-w) for key,w in n)
                if n in seen or u in seen:continue
                seen.add(n)
                yield ('zero',),0,[C]
    print('axis zeros',len(seen),flush=True)

def blocks(d,D):
    deg=int(env("ZD","3"))
    if deg:yield from axis_zero(deg)
    yield from base(d,D)
    if env("MINOR"):
        import minaxis
        yield from minaxis.minor(d)
    if int(env('TDEG',D)):yield from axis_triples(int(env('TDEG',D)))
    if deg:yield from axis4(deg)
if __name__=="__main__":run(*map(int,sys.argv[1:3]))
