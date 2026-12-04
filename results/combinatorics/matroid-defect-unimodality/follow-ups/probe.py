"""Exact-Q cyclic-space ranks for products of K4 graphic matroids and coloops."""
import itertools as I, math, sys
from fractions import Fraction as F
from collections import defaultdict

def factor(edges,nv):
    n=len(edges); ground=(1<<n)-1; rank={}
    for s in range(1<<n):
        par=list(range(nv))
        def find(a):
            while par[a]!=a:a=par[a]
            return a
        for a,(u,v) in enumerate(edges):
            if s>>a&1:par[find(u)]=find(v)
        rank[s]=nv-len({find(k) for k in range(nv)})
    flats=[s for s in rank if all(s&1<<a or rank[s|1<<a]>rank[s] for a in range(n))]
    return {f:(rank[f],n-f.bit_count(),[(g,f^g) for g in flats if rank[g]==rank[f]-1 and g&f==g]) for f in flats},ground,n

def product(factors):
    Fs,top,labels=zip(*factors)
    off=[sum(labels[:j]) for j in range(len(Fs))]
    trans={}
    for x in I.product(*(list(f) for f in Fs)):
        R=sum(f[p][0] for f,p in zip(Fs,x)); S=sum(f[p][1] for f,p in zip(Fs,x))
        tr=[[] for _ in range(sum(labels)+1)]
        for j,(f,p) in enumerate(zip(Fs,x)):
            for q,delta in f[p][2]:
                y=x[:j]+(q,)+x[j+1:]
                for a in range(labels[j]):
                    if delta>>a&1:tr[off[j]+a].append((y,F(1)))
                tr[-1].append((y,F(R*delta.bit_count(),S+delta.bit_count())))
        trans[x]=tr
    return top,trans

def rankrows(top,tr,weighted):
    bases={top:{top:F(1)}}; h=[1]; na=len(tr[top])-int(not weighted)
    while bases:
        dst={}
        for vec in bases.values():
            for a in range(na):
                v=defaultdict(F)
                for x,c in vec.items():
                    for y,d in tr[x][a]:v[y]+=c*d
                v={x:b for x,b in v.items() if b}
                while v:
                    q=min(v)
                    if q not in dst:
                        c=v[q]; dst[q]={x:b/c for x,b in v.items()};break
                    c=v[q]
                    for x,d in dst[q].items():
                        new=v.get(x,0)-c*d
                        if new:v[x]=new
                        else:v.pop(x,None)
        bases=dst
        if bases:h.append(len(bases))
    return h

def fam(s,t):
    fac=[factor(list(I.combinations(range(4),2)),4)]*s+[factor([(0,1)],2)]*t
    top,tr=product(fac); h=rankrows(top,tr,True); c=rankrows(top,tr,False)
    return c,h,[x-y for x,y in zip(h,c)]

if __name__=='__main__':
    args=[(int(sys.argv[1]),int(sys.argv[2]))] if len(sys.argv)>1 else [(1,0),(1,1),(1,2),(2,0),(2,1)]
    for s,t in args:
        c,h,d=fam(s,t);print('K4s',s,'coloops',t,'classical',c,'weighted',h,'defect',d,flush=True)
        if s==1:assert d==[0]+[math.comb(t,j) for j in range(t+1)]+[0,0]
