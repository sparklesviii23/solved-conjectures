"""Independent Bernstein endpoints on each weighted triple."""
from residual import *
from fractions import Fraction as F
def env(name,f):return int(var(name,str(f)))
L=3*Q(var('LOW','0'));U=3*Q(var('HIGH','1'))
@memo(None)
def triple_rows(k,d):
    return [h for _,h in kernels.sample_groups(k,d,env('SL',2),range(-12,13))]
@memo(None)
def power_basis(f):
    y={E():Q(1)}
    for j,h in enumerate(f):
        for t in ((0,),(1,),(1,1),(0,0),(0,1),(2,))[h]:
            c,d=((U,-1),(-L,1),(Q(0),1))[t]
            m={}
            for e,z in y.items():
                if c:push(m,{e:c},z)
                push(m,{plus(e,E(j)):d},z)
            y=m
    return y
def weights(mode,level):
    if level==-1:
        yield (5,5,5),{E(0,1,2):1}
        return
    for f in product(range(2 if level==0 else (3 if level==1 else 5)),repeat=3):
        if mode in 'TS' and f[1]>f[2]:continue
        if sum(x>1 for x in f)>max(1,level-1):continue
        if level==4 and min(f)<2:continue
        if level==3 and sum(x>1 for x in f)<2:continue
        yield f,power_basis(f)
def bundles(d,mode):
    for h in ([0,2,3] if env('FAC',1) else [0]):
        for sub in choose(range(3),h):
            if mode in 'TS' and 1 in sub and 2 not in sub:continue
            for k in (['sca'] if mode=='R' else ['col','nor','sca']):
                for g in triple_rows(k,d-(h+1)//2):
                    g=[a for a in g if not (mode=='S' and k=='col' and a[0]==(0,))]
                    if len(g)>=env('MIN',1):yield k,sub,g
@memo(None)
def productrow(k,x,y,sub):
    out={}
    for s,m in mat(k,x,y):
        for v,r in four.detterms(sub,sub):
            push(out,{inc(m,edges(r)):s*v},1+int(x!=y))
    return out
def local(d,alpha,level):
    for mode in var('CHANNELS','TBSR'):
        d0=min(d,env('DB',d)) if mode in 'BR' else d
        F=list(weights(mode,level))
        for k,sub,g in bundles(d0,mode):
            cols=[[] for _ in F]
            for j,x in enumerate(g):
                for i,y in enumerate(g[:j+1]):
                    X=productrow(k,x,y,sub)
                    cur={}
                    for idx,(f,c) in enumerate(F):
                        H={}
                        for e,l in c.items():
                            if e not in cur:
                                w={}
                                for m,v in X.items():push(w,operation(mode,0,1,m,e,alpha),v)
                                cur[e]=w
                            push(H,cur[e],l)
                        cols[idx].append(H)
            for (f,c),C in zip(F,cols):yield ('tr',mode,k,sub,f),len(g),C
def capacity(d,alpha):
    # scalar trace term of C, det(C)I and adj(C)
    for tp in var('TESTS','cad'):
        for k,sub,g in bundles(d,'T'):
            if sub:continue
            F=list(weights('T',0))
            cols=[[] for _ in F]
            for j,x in enumerate(g):
                for i,y in enumerate(g[:j+1]):
                    X=productrow(k,x,y,sub)
                    H={}
                    for m,v in X.items():
                        h,T=trace(m);a,b,e=m
                        if tp=='c':
                            push(H,{(E(),unit(T)):3*h},v)
                            for w in range(3):
                                y1=canon(-1,-1,e+(((b,w),(w,a)) if a>=0 else ()))
                                push(H,{(E(w),unit(y1)):-1},v)
                        if tp=='a':
                            if a>=0:
                                for z,f,r in adj(3,b,a):
                                    push(H,{(f,unit(canon(-1,-1,e+r))):z},v)
                            elif not var('REJECTED_CONTROL'):
                                # trace adj(tI - X) is the derivative of det(tI - X).
                                for z,f,r in determinant(3):
                                    v0=z*(3-sum(f))
                                    assert v0%3==0
                                    push(H,{(f,unit(canon(-1,-1,e+r))):v0//3},v)
                        if tp=='d':
                            for z,f,r in determinant(3):
                                push(H,{(f,inc(T,r)):h*z},v)
                    for idx,(f,c) in enumerate(F):
                        out={}
                        for e,l in c.items():
                            for (b,m),v in H.items():
                                push(out,reduced(0,plus(e,b),m),v*l)
                        cols[idx].append(out)
            if tp=='a' and k=='sca':continue
            for (f,c),C in zip(F,cols):yield ('pos',tp,k,sub,f),len(g),C
def extended(d,a,b,c,alpha):
    yield from injection(d,a,b,c,alpha)
    if var('TD'):yield from local(int(var('TD')),alpha,env('LEV',2))
    if var('CD'):yield from capacity(int(var('CD')),alpha)
def cc():
    t.blocks=extended
if __name__=='__main__':
    cc();go(*map(int,sys.argv[1:]))
