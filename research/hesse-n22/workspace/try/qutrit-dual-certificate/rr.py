"""Sparse integer echelon form, exact back substitution and diagnostics."""
from faces import *
from heapq import heappush,heappop
import time,functools
def reduce_rows(G):
    start=time.monotonic()
    n=G.shape[1]-1
    eq=[dict(zip(map(int,G.indices[l:r]),map(int,G.data[l:r]))) for l,r in zip(G.indptr,G.indptr[1:])]
    occur=collections.defaultdict(set)
    heap=[];sol=[]
    def select(i):
        d=eq[i]
        if d:heappush(heap,(len(d),i))
    for i,d in enumerate(eq):
        for k in d:occur[k].add(i)
        select(i)
    nnz=G.nnz
    while heap:
        m,i=heappop(heap)
        a=eq[i]
        if not a or len(a)!=m:continue
        def score(k):
            # Prefer a large pivot in this row without too much fill.
            return (len(occur[k])-1)**.68/abs(a[k])**.16
        p=min((k for k in a if k!=n),key=score,default=n)
        if p==n:raise ArithmeticError("inconsistent")
        v=a[p]
        eq[i]=None;sol.append((p,a))
        nnz-=len(a)
        for k in a:occur[k].remove(i)
        for j in list(occur[p]):
            d=eq[j];old=len(d)
            f=d[p];h=math.gcd(v,f)
            s=v//h;t=f//h
            if s!=1:
                for k in d:d[k]*=s
            for k,c in a.items():
                if k in d:
                    y=d[k]-t*c
                    if y:d[k]=y
                    else:
                        del d[k];occur[k].remove(j)
                else:
                    d[k]=-t*c
                    occur[k].add(j)
            nnz+=len(d)-old
            if d:
                g=math.gcd(*d.values())
                if g>1:
                    for k in d:d[k]//=g
                select(j)
        if len(sol)%300==0:print(len(sol),nnz,len(a),abs(v).bit_length(),len(heap),round(time.monotonic()-start,1),flush=True)
    print("rank",len(sol),"nnz",sum(len(d) for _,d in sol),"time",time.monotonic()-start,flush=True)
    return sol
def save(tag,sol):
    with gzip.open(tag+'-piv.gz','wt') as f:json.dump([[p,list(d.items())] for p,d in sol],f)
def load(tag):
    return [(p,dict(t)) for p,t in json.load(gzip.open(tag+'-piv.gz'))]
def echelon(tag):
    G=sparse.load_npz(tag+'eq.npz')
    save(tag,reduce_rows(G))
if __name__=="__main__":echelon(sys.argv[1])
