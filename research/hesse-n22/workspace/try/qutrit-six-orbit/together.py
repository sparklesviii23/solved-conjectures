"""Joint normalized and raw orbit program for six contacts."""
import raw
from raw import sdp,solver,quartic,pool,fit
from contract import *
import moment3 as m
import four,kernels
import sys,time,numpy as np
from collections import Counter
edges=((0,1),(1,0),(1,2),(2,1),(2,0),(0,2))
@memo(None)
def decode(n):
    assert n<16**6
    return tuple(sorted(sum(([e]*((n>>(4*i))%16) for i,e in enumerate(edges)),[])))
def words(A):
    for (i,j),q in [((-1,-1),A.c)]+list(A.B.items()):
        for mon,z in q.items():yield z,canon(i,j,decode(mon))
def triple(H,e,mode,i,j,alpha,M,inc):
    out={}
    for c,u in words(H):push(out,operation(mode,i,j,u,e,alpha),c)
    return out
def cap(name,e,ix,D,inc):
    assert not inc
    for bi,n,ops in sdp.wt.raw(D,False):
        vals=[]
        for H in ops:
            d={}
            for c,u in words(H):
                t,w=trace(u)
                push(d,operation('S',ix,0,w,e,0),3*c*t)
                a,b,x=u
                for j,q in enumerate([m.U,m.V,m.W]):
                    y=canon(-1,-1,x+(((b,j),(j,a)) if a>=0 else ()))
                    push(d,operation('S',ix,0,y,m.add(e,q),0),-c)
            vals.append(d)
        yield ('cap',name,ix,bi),n,vals
@memo(None)
def key4(t):
    k,a,b,x=t
    g=canon(a,b,tuple(divmod(int(e),4) for e in x))
    if k<=2:return reduced(k,pad((1,1,1,1)),unit(g))
    assert k in (4,5)
    e=pad((1,1,2 if k==4 else 1))
    return {i:z*Q(1,N-3) for i,z in reduced(0,e,unit(g)).items()}
def transform4(col):
    d={}
    for t,z in col.items():push(d,key4(t),z)
    return d
def projected(n,d,alpha,mode,charge,minlen):
    for k,c,rows in raw.reps(n,d,mode,charge,minlen):
        cols=[]
        for i,u in enumerate(rows):
            for j,v in enumerate(rows[:i+1]):
                col={}
                for s,t in productrows(k,u,v):
                    e=tuple(counts(t))
                    push(col,operation(mode,0,1,t,e,alpha),s*(1 if i==j else 2))
                cols.append(col)
        yield ('raw',mode,k,c),len(rows),cols
def start():
    for k,v in (('UNIT','2'),('MINORS','1'),('Q','2')):os.environ.setdefault(k,v)
    for e in (fit.U4,fit.U3,fit.U3V,fit.U2V2):
        if e not in m.E:m.E.append(e)
    pool.setup()
    sdp.scatter=triple
    quartic.capacity=sdp.capacity=cap
def more_raw(alpha):
    n,d=map(int,os.getenv('RAW','00'))
    if n:
        for md in os.getenv('MODES','TBSR'):
            yield from projected(n,d,alpha,md,int(os.getenv('CHARGE',2)),int(os.getenv('MINLEN',1)))
def normalized(alpha,a,b,c):
    for key,n,cols in quartic.gram(2,0,alpha,.4,a,b,c,2):
        if n>0:yield key,n,cols
def blocks(d,a,b,c,alpha):
    if d:
        zer=set()
        for col in four.zeroes(2*d+1,0):
            w=transform4(col)
            if w:
                h=tuple(sorted(w.items()))
                if h in zer:continue
                zer.update([h,tuple((t,-z) for t,z in h)])
                yield ('zero',),0,[w]
        print('zeros',len(zer)//2,flush=True)
    yield ('target',),0,[reduced(0,pad((1,)),I)]
    if d:
        for key,n,cols in four.qgram(d,0,alpha,.4,12):
            yield ('quartet',key),n,[transform4(q) for q in cols]
    if a:yield from normalized(alpha,a,b,c)
    yield from more_raw(alpha)
def go(d,a,b,c):
    start()
    al=(1-Q(os.getenv('VIS','.79313')))/3
    if os.getenv('REAL'):al=float(al)
    data=blocks(d,a,b,c,al)
    if os.getenv('COUNT'):
        p=sdp.wt.assemble(data)
        print('dims',p[0].shape,p[1].shape,p[1].nnz,Counter(k[0] for k in p[-1]))
        return
    P=sdp.wt.info(data)
    solver.solve([P],int(os.getenv('IT',45)),float(os.getenv('TOL',2.e-8)))
if __name__=='__main__':go(*map(int,sys.argv[1:5]))
