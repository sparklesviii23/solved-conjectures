"""One exceptional probability exponent among the sampled labels."""
import graph as gp
from functools import lru_cache as memo
from fractions import Fraction as F
import os,sys
def init(n):
    gp.init(n)
    canon.cache_clear()
@memo(None)
def canon(k,tag,m):
    a,b,x=m
    if k==0 and (a==0 or b==0):return None
    t,y=min((r[tag] if tag>=0 else -1,gp.perm(q,r)) for q in (m,gp.conj(m)) for r in gp.perms[k])
    return k,t,*y
def apply(C,kind,t,m,w,al,low,high):
    y,z=gp.tracer(m)
    def val(k,i,m,x):
        r=gp.using(i)
        gp.push(C,canon(k,r[t] if t>=0 else -1,gp.perm(m,r)),x)
    if kind=='T':
        val(1,0,m,w);val(1,0,y,-w*z/3)
        for i,k in enumerate([2,-1,-1]):val(2,i,y,k*z*w)
        val(0,0,m,w);val(0,0,y,-w*z*al)
    elif kind=='B':
        val(0,0,y,w*z*(1-2*al));val(0,0,m,-w)
        val(0,1,m,w);val(0,1,y,-w*z*al)
    elif kind=='S':val(0,0,m,w)
    elif kind=='R':val(0,0,m,w);val(0,1,m,-w*al/(1-2*al))
    else:raise ValueError(kind)
def diverse(kind):
    if kind=='T':return [0,1,3]
    if kind in 'BR':return [0,1,2]
    return [0,1]
def genblocks(d,ex,inc,al,low,hi):
    for kind in 'TBSR':
        for k in (['sca'] if kind=='R' else ['col','nor','sca']):
            h=d if kind in 'TS' else min(d,int(os.getenv("BT",d)))
            for key,gen in gp.generator(k,h):
                for t in (diverse(kind) if ex>=0 else [-1]):
                    r=3 if kind=='T' else 1 if kind=='S' else 2
                    group=[(0,)+s+y for s in gp.permutations(gp.V[1:r]) for y in gp.permutations(gp.V[r:]) if t<0 or ((0,)+s+y)[t]==t]
                    if key!=min(tuple(key[i] for i in r) for r in group):continue
                    cols=[]
                    for a,b1 in enumerate(gen):
                        for j,b2 in enumerate(gen[:a+1]):
                            C={}
                            for s,g in gp.pair(k,b1,b2):
                                apply(C,kind,t,g,s*(1+(a!=j)),al,low,hi)
                            cols.append(C)
                    yield (kind,k,t,1),len(gen),cols
                    if ex>=0 and not os.getenv('OFF'):
                        out=[]
                        for C in cols:
                            D={}
                            for (kk,tt,a,b,x),w in C.items():
                                gp.push(D,(kk,tt,a,b,x),w*(3 if ex==0 else -1))
                                gp.push(D,canon(kk,-1,(a,b,x)),w*(-1 if ex==0 else 3))
                            out.append(D)
                        yield (kind,k,t,-1),len(gen),out
def zeroes(d,tagged):
    seen=set()
    for h,l in gp.rels(2*d+1):
        for k in ([0,1] if h==3 else [0,1,2]):
            for tag in (gp.V if tagged else [-1]):
                C={}
                for s,M in l:gp.push(C,canon(k,tag,M),s)
                if not C:continue
                v=tuple(sorted(C.items()));u=tuple((k,-w) for k,w in v)
                if v in seen or u in seen:continue
                seen.add(v);yield C
def contractable(key,ex,inc=0):
    k,t,a,b,x=key
    if k!=0:return []
    y=gp.occurs((a,b,x))
    return [i for i in range(1,len(y)) if (y[i]<2 if t!=i else ex==0 and y[i]==0)]
def summary(n,d,ex):
    init(n)
    from time import perf_counter as clock
    import collections
    u=clock();p=list(genblocks(d,ex,0,1/12,.4,4))
    ids=set(z for _,_,cols in p for col in cols for z in col)
    print('degree',d,'count',len(p),'sizes',sum(n for _,n,v in p),'max',max(n for _,n,v in p),'cols',sum(len(v) for _,n,v in p),'rows',len(ids),'cats',collections.Counter(z[0] for z in ids),clock()-u,flush=True)
    z=list(zeroes(d,ex>=0))
    r=set(ids).union(*(set(t) for t in z))
    v=[t for t in r if contractable(t,ex)]
    print('zeros',len(z),'all',len(r),'reducible',len(v),'collapsed',sum(len(contractable(t,ex)) for t in v),clock()-u,flush=True)
if __name__=='__main__':summary(*map(int,sys.argv[1:]))
