"""Couple five independent draws to the ordered distinct four- and three-label cones."""
import os,sys,math
from fractions import Fraction as F
import spherical,graph as G
from fit import *
import fit,solver,graph as G
import numpy as np
from itertools import product
from collections import Counter
import scipy.sparse as sp
def parts(n):
    if n==1:yield (0,);return
    for p in parts(n-1):
        for i in range(max(p)+2):yield p+(i,)
def projected(key,scale=3):
    k,a,b,x=key
    assert k==0
    z=[0]+[i for i,n in enumerate(G.occurs((a,b,x))) if i and n]
    n=len(z)
    assert n<=4
    remap={v:i for i,v in enumerate(z)}
    def mon(p):
        r={v:p[i] for i,v in enumerate(z)}
        return four.mon(r[a] if a>=0 else -1,r[b] if b>=0 else -1,
                       tuple(4*r[t//G.N]+r[t%G.N] for t in x if r[t//G.N]!=r[t%G.N]))
    fourcol={}
    trio=[]
    c=-F(9**scale,9**n)
    for p in parts(n):
        d=max(p)+1
        M=mon(p)
        if d==4:
            four.push(fourcol,four.canon(0,M),c)
        elif 0 not in M[:2]:
            e=tuple(p.count(j) for j in range(3))
            den=math.prod(range(7,10-d))
            trio.append((e,0,collapse.convert(M,[0,1,2])*F(c,den)))
    return fourcol,writefields(fields(trio))
def prep():
    for e in (U4,U3,U3V,U2V2,(4,0,0)):
        if e not in E:E.append(e)
def five(n,d,alpha):
    G.init(n)
    gram=list(G.qgram(d,alpha))
    zero=list(G.zeroes(2*d+1))
    row=set(h for _,_,cols in gram for col in cols for h in col)
    row.update(h for col in zero for h in col)
    eligible=sorted(h for h in row if h[0]==0 and sum(bool(k) for k in G.occurs(h[1:])[1:])<=3)
    print("extra",len(row),len(gram),len(zero),len(eligible),Counter(sum(bool(k) for k in G.occurs(h[1:])[1:]) for h in eligible),flush=True)
    ops=[({h:1},*projected(h,int(os.getenv("SCALE5",3)))) for h in eligible]
    return gram,zero,ops
def join(n,d,v,a=12,b=10,c=6):
    t0=clock();alpha=(1-v)/3;m=.4
    prep()
    gram5,zero5,op5=five(n,d,alpha)
    gram4,zero4,op4=fit.add4(4,0,alpha,m,1/alpha-2)
    k5=len(zero5)+len(op5)
    k4=len(zero4)+len(op4)
    def three():
        for i in range(len(zero5)):yield ('zero5',i),0,[{}]
        for i,(_,_,col) in enumerate(op5):yield ('five',i),0,[col]
        for i in range(len(zero4)):yield ('zero4',i),0,[{}]
        for i,(_,col) in enumerate(op4):yield ('four',i),0,[col]
        yield from quartic.gram(2,0,alpha,m,a,b,c,2)
    B=wt.info(three())
    N=B[0].shape[1]
    def fourth():
        for i in range(len(zero5)):yield ('zero5',i),0,[{}]
        for i,(_,col,_) in enumerate(op5):yield ('five',i),0,[col]
        for i,col in enumerate(zero4):yield ('zero4',i),0,[col]
        for i,(h,col) in enumerate(op4):yield ('four',i),0,[h]
        for i in range(N-k4-k5):yield ('three',i),0,[{}]
        yield from gram4
    A=wt.info(fourth())
    def fifth():
        for i,col in enumerate(zero5):yield ('zero5',i),0,[col]
        for i,(h,_,_) in enumerate(op5):yield ('five',i),0,[h]
        for i in range(N-k5):yield ('other',i),0,[{}]
        yield from gram5
    C=wt.info(fifth())
    print('ready',clock()-t0,flush=True)
    return C,A,B
if __name__=="__main__":
    spherical.setup()
    if len(sys.argv)==3:
        prep();five(*map(int,sys.argv[1:]),1/12)
    else:
        P=join(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),*map(int,sys.argv[4:]))
        solver.solve(P,int(os.getenv("IT",60)),float(os.getenv('TOL',2.e-7)))
