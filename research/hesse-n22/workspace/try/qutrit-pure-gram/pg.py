"""SOS prototype with four normal null rays and one pure cost."""
from words import *
import raw,sdp,solver,sys
from itertools import permutations
from collections import defaultdict
F=4 # always unit
SUP=(1,3,3,0,2,2)
@memo(None)
def maps(k,used):
    l=SUP[k]
    front=[tuple(range(l))]
    if k==1:front=list(permutations(range(3)))
    if k==2:front=[(0,1,2),(0,2,1)]
    if k==4:front=[(0,1),(1,0)]
    out=[]
    for f in front:
        for q in permutations(range(l,l+len(used))):
            p=list(range(N))+[-1];p[:l]=f
            for i,j in zip(used,q):p[i]=j
            out.append(p)
    return out
@memo(None)
def image(k,m):
    a,b,x=m
    if k==0 and 0 in (a,b):return {}
    if (F,F) in x:return image(k,canon(a,b,(w for w in x if w!=(F,F))))
    c=counts(m)
    l=SUP[k]
    used=tuple(i for i in range(l,F) if c[i])
    for z in used:
        if c[z]!=1 or (not (z,F) in x and not (F,z) in x):continue
        v=next((i for i,j in x if j==z),None)
        w=next((j for i,j in x if i==z),None)
        y=[e for e in x if z not in e]
        if a==z:term=canon(w,b,y)
        elif b==z:term=canon(a,v,y)
        else:term=canon(a,b,y+[(v,w)])
        free=F-l-len(used)+1
        ans={}
        push(ans,image(k,term),Q(2,free))
        for j in tuple(range(l))+used:
            if j==z:continue
            p=list(range(N))+[-1];p[z]=j
            push(ans,image(k,change(m,p)),Q(-1,free))
        return ans
    best=min(change(t,p) for p in maps(k,used) for t in (m,star(m)))
    return {(k,*best):Q(1)}
def pure(m):
    a,b,x=m
    return canon(-1,-1,x+(((F,a),(b,F)) if a>=0 else ()))
@memo(None)
def emit(mode,m,al):
    d={}
    t,H=trace(m)
    def add(k,g,c):push(d,image(k,g),c)
    if mode=='S':add(0,m,1)
    if mode=='E':add(3,H,t)
    if mode=='R':
        assert m[0]==-1
        add(0,m,1)
        add(0,relabel(m,0,1),-al/(1-2*al))
    if mode=='B':
        add(0,relabel(m,0,1),1)
        add(0,m,-1)
        add(0,H,(1-2*al)*t)
        add(0,relabel(H,0,1),-al*t)
    if mode=='D': # normal 0 twice, pure once
        add(3,pure(m),1)
        add(0,m,-1)
        add(0,H,(1-2*al)*t)
        add(3,H,-al*t)
    if mode=='C': # pure twice, normal 0 once
        add(0,m,1)
        add(3,pure(m),-1)
        add(3,H,(1-2*al)*t)
        add(0,H,-al*t)
    if mode=='T':
        add(0,m,1)
        add(0,H,-al*t)
        add(1,m,1)
        add(1,H,Q(-t,3))
        add(2,H,2*t)
        add(2,relabel(H,0,1),-t)
        add(2,relabel(H,0,2),-t)
    if mode=='U': # normal output of pair with pure third
        add(0,m,2)
        add(0,H,-2*al*t)
        add(4,m,2)
        add(4,H,Q(-2*t,3))
        add(5,H,t)
    if mode=='V': # pure output, average over two orders
        add(3,pure(m),1)
        add(3,H,-al*t)
        add(4,m,1)
        add(4,H,Q(-t,3))
        add(5,H,Q(-t,2))
        add(5,relabel(H,0,1),Q(-t,2))
    return d
@memo(None)
def terms(n,d,charge):
    # use indices 0..n-1 followed by F
    p=list(range(n))+[F]
    dct=raw.templates(n+1,'svn',d,charge)
    out={}
    for (kind,c),rows in dct.items():
        w=[]
        for i,x in rows:
            if (n,n) in x:continue
            if kind=='n':i=(p[i[0]],p[i[1]])
            if kind=='v':i=p[i]
            w.append((i,tuple((p[a],p[b]) for a,b in x)))
        if w:out[kind,c]=w
    return out
def reps(n,d,mode,charge,minlen):
    sym={'S':1,'R':2,'B':2,'T':3,'U':2,'V':2,'D':1,'C':1,'E':0}[mode]
    if n<sym:return
    g=terms(n,d,charge)
    for (kind,c),rows in g.items():
        if mode in 'ER' and kind!='s':continue
        if mode=='T' and c[1]<c[2]:continue
        if mode=='V' and c[0]<c[1]:continue
        if tuple(sorted(c[sym:n],reverse=True))!=c[sym:n]:continue
        if len(rows)<minlen:continue
        if mode=='S' and kind=='v':rows=[r for r in rows if r[0]!=0]
        if rows:yield kind,c,rows
@memo(None)
def timesH(mode,m,al):
    a,b,x=m
    # scalar feature times the positive residual. Applied to s mode.
    assert a<0
    d={}
    push(d,emit(mode,m,al),2)
    for i in range(F):push(d,emit(mode,canon(i,i,x),al),-1)
    return d
@memo(None)
def htrace(mode,m,al):
    a,b,x=m
    d={}
    push(d,emit(mode,m,al),6)
    for i in range(F):push(d,emit(mode,canon(a,b,x+((i,i),)),al),-1)
    return d
def sequence(n,d,al,types,charge,minlen=1,hm=0):
    for mode in types:
        for k,c,rows in reps(n,d,mode,charge,minlen):
            if k!='s' and hm==1:continue
            if mode=='R' and hm==1:continue
            cols=[]
            fn=[emit,timesH,htrace][hm]
            for i,u in enumerate(rows):
                for j,v in enumerate(rows[:i+1]):
                    col={}
                    for s,m in productrows(k,u,v):
                        push(col,fn(mode,m,al),s*(1 if i==j else 2))
                    cols.append(col)
            yield (mode,k,c,hm),len(rows),cols
def blocks(n,d,al):
    yield ('target',),0,[image(3,I) if not os.getenv('NORMAL') else image(0,I)]
    yield from sequence(n,d,al,os.getenv('MODES','UVTBCDSER'),int(os.getenv('CHARGE',2)))
    if os.getenv("HP","1")=="1":
        yield from sequence(n,d-1,al,os.getenv('HMODES','UVTBCDSE'),int(os.getenv('CHARGE',2)),hm=1)
        yield from sequence(n,d-1,al,os.getenv('TRMODES','CBSE'),int(os.getenv('CHARGE',2)),hm=2)
def run(n,d):
    v=Q(os.getenv("VIS",".79313"))
    P=sdp.wt.info(blocks(n,d,(1-v)/3))
    solver.solve([P],int(os.getenv('IT',45)),float(os.getenv('TOL',2.e-8)))
if __name__=="__main__":
    run(*map(int,sys.argv[1:3]))
