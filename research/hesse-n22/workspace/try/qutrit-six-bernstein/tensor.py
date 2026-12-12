"""Independent geometric cones on symmetric Bernstein nodes in three local weights."""
import spherical,fit,pool,sdp,solver,moment3
from moment3 import *
import os,sys,math,itertools,functools
import numpy as np
from time import perf_counter as clock
def orders(e):
    return [(tuple(e[r.index(j)] for j in base),r) for r in perms]
def setup():
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    moment3.mapto=pool.mapto=orders
    E[:]=list(itertools.product(range(3),repeat=3))
    return pool.setup()
def coord(l,h,i,t,d=2):
    if not t:return 1.
    if t==1:return l+(h-l)*i/d
    assert t==2
    return ((d-i)*(d-i-1)*l*l+2*i*(d-i)*l*h+i*(i-1)*h*h)/(d*(d-1))
def evalcol(col,ev):
    out={}
    for (e,_,m,k,y),z in col.items():
        key=m,k,y
        out[key]=out.get(key,0.)+ev[e]*float(z)
    return {k:v for k,v in out.items() if abs(v)>1.e-13}
def geom(c,a,alpha,L,D):
    ratio={(i,j):alpha/(1-2*alpha) for i in c for j in c}
    for mode,i,j in orbits(c):
        for ix,n,ops in sdp.wt.raw(a,mode=='R'):
            cols=[]
            for H in ops:
                out=blank()
                apply(out,c,mode,i,j,H,ratio,alpha)
                cols.append(dict(expand(out)))
            yield (mode,i,j,ix),n,cols
    # Lower weight endpoints give valid constant localizers.
    if not L or not D:return
    for mode,i,j in orbits(c):
        if mode!='S':continue
        for ix,n,ops in sdp.wt.raw(D,False):
            cols=[]
            for H in ops:
                g=H.tr()*3
                for h in base:
                    g-=L*(H.c+sum((m*G[j,h]*G[h,i] for (i,j),m in H.B.items()),P()))
                out=blank()
                apply(out,c,'S',i,j,I*g,ratio,alpha)
                cols.append(dict(expand(out)))
            yield ('P',i,j,ix),n,cols
def build(v,d,a,D,l,h,nodes=None,t=2):
    alpha=(1-v)/3
    engine=setup()
    start=clock()
    gram,zero,op=engine.add4(d,0,alpha,.4,1/alpha-2)
    tr=[w for _,_,[w] in columns(int(os.getenv('HPOW','2')),0)]
    def fourfold():
        for q in zero:yield 0,0,[q]
        for x,_ in op:yield 1,0,[x]
        for _ in tr:yield 2,0,[{}]
        yield from gram
    P=[sdp.wt.info(fourfold())]
    print('four total',clock()-start,flush=True)
    if nodes is None:nodes=list(itertools.combinations_with_replacement(range(t+1),3))
    tab={}
    for c in nodes:
        ev={e:math.prod(coord(l,h,b,j,t) for b,j in zip(c,e)) for e in E}
        col=tuple(c.index(z) for z in c)
        if col not in tab:tab[col]=list(geom(col,a,alpha,l,D))
        def three():
            for _ in zero:yield 0,0,[{}]
            for _,x in op:yield 1,0,[evalcol(x,ev)]
            for q in tr:yield 2,0,[evalcol(q,ev)]
            yield from tab[col]
        print('node',c,flush=True)
        P.append(sdp.wt.info(three()))
    print('ready',clock()-start,flush=True)
    return P
if __name__=='__main__':
    v,d,a,D,l,h=sys.argv[1:]
    P=build(float(v),int(d),int(a),int(D),float(l),float(h),t=int(os.getenv("DEG",2)))
    solver.solve(P,int(os.getenv("IT",48)),float(os.getenv('TOL',2.e-8)))
